#!/usr/bin/env python3
"""Klasifikasi frame video Nate (2 fps): ada muka (Haar) atau gak + scene cut -> analysis/nate-segs.json"""
import cv2, glob, json, os, numpy as np
fs = sorted(glob.glob('sumber/f2/*.jpg'))
casc = cv2.CascadeClassifier(cv2.data.haarcascades + 'haarcascade_frontalface_default.xml')
rows, prev = [], None
for i, f in enumerate(fs):
    im = cv2.imread(f); g = cv2.cvtColor(im, cv2.COLOR_BGR2GRAY)
    faces = casc.detectMultiScale(g, 1.15, 5, minSize=(40, 40))
    big = max([w * h for (x, y, w, h) in faces], default=0)
    h = cv2.calcHist([cv2.resize(im, (64, 36))], [0, 1, 2], None, [8, 8, 8], [0, 256] * 3).flatten(); h /= h.sum()
    cut = 0 if prev is None else float(np.abs(h - prev).sum())
    prev = h
    rows.append(dict(t=i / 2, face=int(big > 2500), fa=int(big), cut=round(cut, 3), lum=round(float(g.mean()), 1)))
json.dump(rows, open('analysis/nate-frames.json', 'w'))
# gabung jadi segmen tanpa muka
segs, cur = [], None
for r in rows:
    nf = not r['face']
    if nf and cur is None: cur = [r['t'], r['t']]
    elif nf: cur[1] = r['t']
    elif cur: segs.append(cur); cur = None
if cur: segs.append(cur)
segs = [s for s in segs if s[1] - s[0] >= 1.0]
json.dump(segs, open('analysis/nate-segs.json', 'w'))
tot = sum(s[1] - s[0] + .5 for s in segs)
print(len(segs), 'segmen tanpa muka, total', round(tot), 'dtk')
for s in segs: print(f"{int(s[0]//60)}:{s[0]%60:04.1f}-{int(s[1]//60)}:{s[1]%60:04.1f} ({s[1]-s[0]+.5:.1f}s)")
