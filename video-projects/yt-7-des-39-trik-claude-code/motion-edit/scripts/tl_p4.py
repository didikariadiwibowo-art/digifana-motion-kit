"""Agen 4: lv2 (446,9) -> k16 (595,8). Trik 11 (dokumentasi), 12 (95% yakin + Grill Me), 13 (beberapa rencana),
14 (be ambitious), 15 (kalimat owner/maintainer). Kartu lv2 & k11..k15 punya koordinator (tl_p0)."""
S = [
    # trik 11 (k11 ±452,4)
    ('g4-docs', 'G', 'buat ngerti cloud', 455),            # ±455,3  kasih dokumentasi ke Claude, minta jelasin
    ('a4-pasangin', 'A', 'jadi kalau ada trik', 463),      # ±463,0  belum ngerti? minta Claude yang masangin
    # trik 12 (k12 ±469,7)
    ('g4-95', 'G', 'taruh di akhir', 472),                 # ±472,6  kalimat "tanya saya terus sampai 95% yakin"
    ('a4-nemuin', 'A', 'Dengan kalimat ini', 481),         # ±481,4  Claude nemuin bagian yang belum kamu pikirin
    ('w4-grill', 'G', 'Buat project yang', 487),           # ±487,3  plate github mattpocock/skills: grill-me, grill-with-docs
    # trik 13 (k13 ±499,1)
    ('g4-rencana', 'G', 'Suruh Claude bikin', 502),        # ±502,7  3 rencana -> paling mungkin berhasil -> sudut pandang orang
    # trik 14 (k14 ±518,9)
    ('a4-ambisius', 'A', 'Artinya kamu minta', 521),       # ±522,0  Claude cenderung bikin versi paling sederhana
    ('g4-lengkap', 'G', 'Jadi kalau kamu nyuruh', 528),    # ±529,0  halaman pengaturan: versi minimal -> versi lengkap
    ('a4-serahin', 'A', 'Trik ini sebenarnya', 542),       # ±542,3  serahin lebih banyak kerjaan ke AI
    # trik 15 (k15 ±554,3)
    ('w4-owner', 'G', 'Kalimatnya itu seperti', 557),      # ±558,0  plate panduan Fable 5.2: kalimat owner + terjemahan
    ('w4-75', 'G', 'Di uji coba', 570),                    # ±571,1  <10% -> ±75%, token +70–80%, ngubah yang gak diminta
    ('a4-milik', 'A', 'Jadi, jangan pakai', 588),          # ±588,5  jangan buat perbaikan kecil; AI merasa kerjaan miliknya
]
