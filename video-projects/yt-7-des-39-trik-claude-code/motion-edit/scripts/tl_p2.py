"""Agen 2: trik 3 (context rot), 4 (auto compact), 5 (cara nulis larangan). Rentang k03 (150,96) -> k06 (295,40).
Frasa = persis whisper (transcript-l3). Kartu k03/k04/k05 punya koordinator (tl_p0)."""
S = [
    # trik 3 · context rot  (k03 150,96)
    ('a2-kotor', 'A', 'atau bahasa gampangnya', 153),      # 153,88  (+2,9 dtk dari kartu)
    ('g2-token', 'G', 'isi ini dihitung', 161),            # 161,34
    ('w2-boolean', 'G', 'bulan September', 166),           # 166,84
    ('a2-fokus', 'A', 'artinya percakapan', 185),          # 185,64
    ('g2-clear', 'G', 'Jadi kalau kamu udah', 194),        # 194,32
    ('g2-skill', 'G', 'tapi sebelum percakapannya', 203),  # 203,52
    # trik 4 · auto compact  (k04 216,80)
    ('g2-compact', 'G', 'udah kepanjangan', 219),          # 219,70  (+2,9 dtk)
    ('w2-400k', 'G', 'di versi terbaru', 232),             # 232,74
    ('g2-autocmd', 'G', 'kemudian kalau mau', 239),        # 239,54
    ('a2-untung', 'A', 'memang ada', 249),                 # 249,06
    # trik 5 · larangan  (k05 257,84)
    ('g2-kapital', 'G', 'dilakukan ya', 260),              # 261,02  (+3,2 dtk)
    ('w2-never', 'G', 'model terbaru', 268),               # 268,48
    ('g2-tulis', 'G', 'Jadi kasih alasan', 277),           # 277,50
    ('a2-izin', 'A', 'Kalau ada yang beneran', 287),       # 287,36 -> k06 295,40
]
