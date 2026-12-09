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
    # Une seule graphie différente, entourée de deux mots repérés dans l'ordre.
    # Ex. « Lysaveta » dans la transcription et « Lizaveta » dans le script.
    parts = [part for _, _, _, tokens in expected for part in tokens]
    for i, part in enumerate(parts[1:-1], start=1):
        before, after = matches.get(i-1), matches.get(i+1)
        if i in matches or before is None or after != before+2:
            continue
        heard, word = actual[before+1]
        similar = (min(len(heard), len(part)) >= 4 and heard[0] == part[0] and
                   SequenceMatcher(None, heard, part).ratio() >= .75)
        if similar and (word.probability or 0) >= .25:
            matches[i] = before+1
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


def repair_gaps(model, waveform, voices, timings, sample_rate=16000):
    """Réécoute les petits passages entre deux mots déjà repérés."""
    groups = [[]]
    for plan, voice in enumerate(voices):
        if voice.startswith("("):
            groups.append([])
        else:
            groups[-1].extend((plan, i, token) for i, token in enumerate(voice.split())
                              if lexical_parts(token))

    repaired = set()
    for tokens in groups:
        def span(k):
            plan, index, _ = tokens[k]
            return timings[plan][index]

        cursor = 0
        while cursor < len(tokens):
            if span(cursor):
                cursor += 1
                continue
            start = cursor
            while cursor < len(tokens) and not span(cursor):
                cursor += 1
            if cursor == len(tokens) or cursor-start > 4 or (start == 0 and tokens[0][0] != 0):
                continue

            before = span(start-1) if start else None
            after = span(cursor)
            left = before[1] if before else 0
            right = after[0]
            count = cursor-start
            if not count*.06 <= right-left <= min(2.4, count*.7):
                continue

            first = start-1 if before else start
            clip_start = max(0, round(((before[0] if before else 0)-.12)*sample_rate))
            clip_end = min(len(waveform), round((after[1]+.12)*sample_rate))
            offset = clip_start / sample_rate
            window = " ".join(token for _, _, token in tokens[first:cursor+1])
            result = model.align(waveform[clip_start:clip_end], window, language="fr", verbose=None)
            try:
                local, flags = align_plans([window], result.all_words() if result else [])
            except ValueError:
                continue
            local = local[0]
            doubtful = {flag.split(" · ", 1)[1].rsplit(" (", 1)[0] for flag in flags}
            if any(not entry for entry in local):
                continue
            if abs(local[-1][0]+offset-right) > .25:
                continue
            if before and abs(local[0][1]+offset-left) > .25:
                continue

            for k in range(start, cursor):
                plan, i, token = tokens[k]
                if token in doubtful:
                    continue
                begin, end = local[k-first]
                begin, end = max(left, begin+offset), min(right, end+offset)
                if end-begin >= .055:
                    timings[plan][i] = [float(round(begin, 3)), float(round(end, 3))]
                    repaired.add((plan, i))

    return repaired


def align_recording(model, waveform, voices, transcript):
    """Transcrit l'audio, puis recale les mots qui manquent dans leur voisinage."""
    recognized = model.transcribe_original(
        waveform, language="fr", word_timestamps=True, fp16=False,
    )
    words = [SimpleNamespace(**word) for segment in recognized["segments"]
             for word in segment.get("words", [])]
    try:
        timings, _ = reconcile_transcript(voices, words)
    except ValueError:
        result = model.align(waveform, transcript, language="fr")
        if result is None:
            raise ValueError("Aucun mot n’a pu être calé sur la voix.")
        return (*align_plans(voices, result.all_words()), 0)

    repaired = repair_gaps(model, waveform, voices, timings)
    review = [
        f"plan {plan+1} · {token} (non retrouvé)"
        for plan, voice in enumerate(voices) if timings[plan]
        for i, token in enumerate(voice.split())
        if lexical_parts(token) and timings[plan][i] is None
    ]
    return timings, review, len(repaired)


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
        from whisper import load_audio
    except ImportError:
        parser.exit(1, "Installe stable-ts avec python -m pip install stable-ts.\n")

    model = stable_whisper.load_model(args.model)
    try:
        timings, doubtful, repaired = align_recording(model, load_audio(str(audio)), voices, transcript)
    except ValueError as exc:
        parser.exit(1, f"{exc}\n")

    output = audio.with_suffix(".timings.json")
    data = {"version": 1, "voices": voices, "words": timings, "review": doubtful}
    with tempfile.NamedTemporaryFile(mode="w", encoding="utf-8", dir=output.parent, delete=False) as temp:
        json.dump(data, temp, ensure_ascii=False, allow_nan=False)
        temp.write("\n")
    Path(temp.name).chmod(0o644)
    Path(temp.name).replace(output)
    print(output.relative_to(root))
    if repaired:
        print(f"Mots recalés au second passage : {repaired}")
    for warning in doubtful:
        print(f"À vérifier : {warning}")


if __name__ == "__main__":
    main()
