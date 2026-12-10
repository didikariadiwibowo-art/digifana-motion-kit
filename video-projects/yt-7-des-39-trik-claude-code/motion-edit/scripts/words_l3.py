#!/usr/bin/env python3
"""Gabung token whisper per potongan -> analysis/words-l3.json [{w,s,e}] (detik absolut) + transcript-l3.txt (segmen bertimestamp).
Waktu kata = t_dtw token pertama (whisper -nfa -dtw medium); offsets biasa meleset sampai ±0,5 dtk.
Segmen yang mulai <0,6 dtk sebelum ujung potongan dibuang (whisper suka halusinasi di ujung, mis. "jangan lupa subscribe")."""
import json
from pathlib import Path
P = Path(__file__).resolve().parents[1]; A = P / 'analysis'
chunks = json.loads((A / 'chunks.json').read_text())
words, lines = [], []
for c in chunks:
    f = A / f"chunks-l3/{c['i']:03d}.json"
    if not f.exists(): break
    for seg in json.loads(f.read_text())['transcription']:
        if c['start'] + seg['offsets']['from'] / 1000 > c['end'] - 0.6:
            continue
        lines.append(f"[{c['start'] + seg['offsets']['from']/1000:7.2f}] {seg['text'].strip()}")
        for t in seg['tokens']:
            tx = t['text']
            if tx.startswith('[_') or not tx.strip() and not tx: continue
            s = c['start'] + (t['t_dtw'] / 100 if t.get('t_dtw', -1) >= 0 else t['offsets']['from'] / 1000)
            e = c['start'] + t['offsets']['to'] / 1000
            if tx.startswith(' ') or not words or words[-1].get('closed'):
                words.append({'w': tx.strip(), 's': round(s, 3), 'e': round(e, 3)})
            else:
                words[-1]['w'] += tx; words[-1]['e'] = round(e, 3)
        if words: words[-1]['closed'] = True
for w in words: w.pop('closed', None)
words = [w for w in words if w['w']]
# akhir kata = awal kata berikutnya (maks +0,7 dtk) — t_dtw cuma titik onset
for a, b in zip(words, words[1:]):
    a['e'] = round(min(b['s'], a['s'] + 0.7) if b['s'] > a['s'] else a['s'] + 0.2, 3)
words[-1]['e'] = round(words[-1]['s'] + 0.5, 3)
(A / 'words-l3.json').write_text(json.dumps(words, ensure_ascii=False))
(A / 'transcript-l3.txt').write_text('\n'.join(lines) + '\n')
print(len(words), 'words', len(lines), 'lines', 'until', words[-1]['e'])
