#!/usr/bin/env python3
"""Contact sheet segmen tanpa muka video Nate: tiap segmen 3 sampel (awal/tengah/akhir) dengan label detik."""
import json, cv2, numpy as np, sys
segs = json.load(open('analysis/nate-segs.json'))
cells = []
for k, (a, b) in enumerate(segs):
    for t in (a + .5, (a + b) / 2, b):
        i = int(round(t * 2)) + 1
        im = cv2.imread(f'sumber/f2/{i:04d}.jpg')
        im = cv2.resize(im, (400, 225))
        cv2.rectangle(im, (0, 0), (170, 26), (0, 0, 0), -1)
        cv2.putText(im, f'S{k:02d} {int(t//60)}:{t%60:04.1f}', (4, 19), cv2.FONT_HERSHEY_SIMPLEX, .55, (0, 200, 255), 1)
        cells.append(im)
per = 48
for s in range(0, len(cells), per):
    cc = cells[s:s + per]
    while len(cc) % 6: cc.append(np.zeros_like(cells[0]))
    rows = [np.hstack(cc[r:r + 6]) for r in range(0, len(cc), 6)]
    cv2.imwrite(f'analysis/segsheet-{s // per}.jpg', np.vstack(rows), [cv2.IMWRITE_JPEG_QUALITY, 80])
print(len(cells), 'cells')
