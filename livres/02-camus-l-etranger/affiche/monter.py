"""Livre 2 · pose les bruitages sur out/ep.mp4. python3 …/monter.py sortie.mp4"""
import subprocess, sys
S = [('page', 4.02, -14)]+[('coup-de-canne', t, -24+i*11/7) for i, t in enumerate((6.31, 6.43, 6.56, 6.70, 6.85, 7.02, 7.19, 7.38))]+[('eau-versee', 15.45, -17), ('vagues', 17.86, -13), ('vagues', 24.60, -15), ('porte-claquee', 61.90, -12)]+[(f'coup-0{i+1}', t, v) for i, (t, v) in enumerate(((44.12, -4), (45.05, -7), (45.50, -7), (45.95, -8), (46.40, -8)))]
c = ['ffmpeg', '-v', 'error', '-y', '-i', 'out/ep.mp4']; f = ''
for i, (n, t, v) in enumerate(S): c += ['-i', f'sons/{n}.mp3']; f += f"[{i+1}]{'atrim=0:1.8,afade=t=out:st=1.1:d=0.7,' if t == 24.60 else ''}volume={v:.2f}dB,adelay={round(t*1000)}:all=1[s{i}];"
f += '[0:a]'+''.join(f'[s{i}]' for i in range(len(S)))+f'amix=inputs={len(S)+1}:duration=first:normalize=0,alimiter=limit=0.95[o]'
subprocess.run(c+['-filter_complex', f, '-map', '0:v', '-map', '[o]', '-c:v', 'copy', '-c:a', 'aac', '-b:a', '192k', sys.argv[1]], check=True)
