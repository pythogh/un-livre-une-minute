#!/usr/bin/env python3
"""Aligne les mots d'un livre sur sa voix off avec stable-ts."""

import argparse
from difflib import SequenceMatcher
import json
import math
from pathlib import Path
import re
import tempfile
from types import SimpleNamespace
import unicodedata

from book import load_books, slug


def normalized(text):
    return "".join(
        char for char in unicodedata.normalize("NFKC", text).casefold()
        if char.isalnum()
    )


def align_plans(voices, aligned):
    """Associe les groupes du modèle aux mots affichés, même avec des apostrophes."""
    words = []
    actual = ""
    for word in aligned:
        chars = normalized(word.word)
        if chars:
            words.append((len(actual), len(actual) + len(chars), word))
            actual += chars

    expected = "".join(normalized(voice) for voice in voices if not voice.startswith("("))
    if actual != expected:
        raise ValueError("Le modèle n'a pas restitué tous les mots du script.")

    offset = cursor = 0
    plans = []
    doubtful = []
    for index, voice in enumerate(voices, start=1):
        timings = []
        plans.append(timings)
        if voice.startswith("("):
            continue
        for token in voice.split():
            size = len(normalized(token))
            if not size:
                timings.append(None)
                continue
            end = offset + size
            while words[cursor][1] <= offset:
                cursor += 1
            first = last = words[cursor][2]
            while words[cursor][1] < end:
                cursor += 1
                last = words[cursor][2]
            start, stop = first.start, last.end
            if math.isfinite(start) and math.isfinite(stop) and 0 <= start < stop:
                timings.append([start, stop])
                if min(first.probability or 0, last.probability or 0) < 0.25:
                    doubtful.append(f"plan {index} · {token} ({start:.2f} s)")
            else:
                timings.append(None)
                doubtful.append(f"plan {index} · {token} (sans timing)")
            offset = end
    if not any(timing for plan in plans for timing in plan):
        raise ValueError("Aucun mot n'a pu être calé sur la voix.")
    return plans, doubtful


def lexical_parts(text):
    text = unicodedata.normalize("NFKD", text.casefold().replace("œ", "oe"))
    text = "".join(char for char in text if not unicodedata.combining(char))
    return re.findall(r"[^\W_]+", text)


def reconcile_transcript(voices, recognized):
    """Retrouve les mots du script qui sont confirmés par la transcription."""
    expected = [(i, j, token, lexical_parts(token))
                for i, voice in enumerate(voices) if not voice.startswith("(")
                for j, token in enumerate(voice.split()) if lexical_parts(token)]
    actual = [(part, word) for word in recognized for part in lexical_parts(word.word)]
    matcher = SequenceMatcher(
        None, [part for _, _, _, parts in expected for part in parts],
        [part for part, _ in actual], autojunk=False,
    )
    matches = {block.a + offset: block.b + offset
               for block in matcher.get_matching_blocks() for offset in range(block.size)}
    plans = [[] if voice.startswith("(") else [None] * len(voice.split()) for voice in voices]
    review = []
    offset = 0
    for i, j, token, parts in expected:
        first = matches.get(offset)
        last = matches.get(offset + len(parts) - 1)
        if first is not None and last == first + len(parts) - 1:
            start, end = actual[first][1].start, actual[last][1].end
            if math.isfinite(start) and math.isfinite(end) and 0 <= start < end:
                plans[i][j] = [start, end]
        if plans[i][j] is None:
            review.append(f"plan {i + 1} · {token} (non retrouvé)")
        offset += len(parts)
    if len(review) > len(expected) * .5:
        raise ValueError("Moins de la moitié du script a été retrouvée dans la voix off.")
    return plans, review


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("livre", help="identifiant dans index.html ou nom du fichier voix sans .mp3")
    parser.add_argument("--model", default="small", help="modèle Whisper multilingue")
    args = parser.parse_args()
    root = Path(__file__).resolve().parent.parent
    books = load_books((root / "index.html").read_text(encoding="utf-8"))
    entry = books.get(args.livre) or next((b for b in books.values() if slug(b) == args.livre), None)
    if entry is None:
        parser.error("Livre inconnu. Identifiants : " + ", ".join(books))

    audio = root / (entry.get("voix") or f"voix/{slug(entry)}.mp3")
    if not audio.is_file():
        parser.error(f"Voix off introuvable : {audio}")
    voices = [plan[1] for plan in entry["P"]]
    transcript = " ".join(voice for voice in voices if not voice.startswith("("))
    if not normalized(transcript):
        parser.error("Ce livre ne contient aucun texte à aligner.")

    try:
        import stable_whisper
    except ImportError:
        parser.exit(1, "Installe stable-ts avec python -m pip install stable-ts.\n")

    model = stable_whisper.load_model(args.model)
    result = model.align(str(audio), transcript, language="fr")
    try:
        direct = align_plans(voices, result.all_words() if result else [])
    except ValueError:
        direct = None

    def coverage(alignment):
        return sum(word is not None for plan in alignment[0] for word in plan)

    spoken = sum(bool(normalized(token)) for voice in voices if not voice.startswith("(")
                 for token in voice.split())
    missing_plan = direct and any(plan and not any(plan) for plan in direct[0])
    alignment = direct
    if direct is None or coverage(direct) < spoken * .85 or missing_plan:
        print("Alignement direct incomplet. Vérification avec une transcription du MP3.", flush=True)
        transcript_result = model.transcribe_original(
            str(audio), language="fr", word_timestamps=True, fp16=False,
        )
        recognized = [SimpleNamespace(**word) for segment in transcript_result["segments"]
                      for word in segment.get("words", [])]
        try:
            fallback = reconcile_transcript(voices, recognized)
        except ValueError as exc:
            if direct is None or coverage(direct) < spoken * .5:
                parser.exit(1, f"{exc}\n")
        else:
            if direct is None or coverage(fallback) > coverage(direct):
                alignment = fallback
    timings, doubtful = alignment

    output = audio.with_suffix(".timings.json")
    data = {"version": 1, "voices": voices, "words": timings, "review": doubtful}
    with tempfile.NamedTemporaryFile(mode="w", encoding="utf-8", dir=output.parent, delete=False) as temp:
        json.dump(data, temp, ensure_ascii=False, allow_nan=False)
        temp.write("\n")
    Path(temp.name).chmod(0o644)
    Path(temp.name).replace(output)
    print(output.relative_to(root))
    for warning in doubtful:
        print(f"À vérifier : {warning}")


if __name__ == "__main__":
    main()
