"""Agen 8: trik 35–39 + penutup + kartu akhir (k35 1182,8 → akhir 1371,1). Kartu k35..k39 punya koordinator."""
S = [
    ('g8-goal', 'G', 'kamu tentuin garis', 1185),            # T35 /goal: garis finis + evaluator tiap putaran (plate docs goal)
    ('g8-ultra', 'G', 'atau kita Chang', 1199),              # T36 ultracode / workflow → puluhan–ratusan agen (plate docs workflows)
    ('g8-video', 'G', 'misalnya kamu mau bikin motion', 1209),  # T36 contoh: video 20 menit → 20 potongan → 20 agen
    ('a8-cepat', 'A', 'cara ini bikin', 1216),               # T36 muka: lebih cepat + kualitas lebih bagus
    ('g8-adv1', 'G', 'kerjaan sehari-hari tetap', 1222),     # T37 model biasa + ketik /advisor fable
    ('g8-momen', 'G', 'Cloud bakal minta pendapat', 1231),   # T37 3 momen konsultasi
    ('a8-hemat', 'A', 'Cloud sendiri itu yang', 1240),       # T37 muka: Claude yang mutusin, gak bayar Fable tiap pesan
    ('w8-advisor', 'G', 'Fitur ini jujur', 1247),            # T37 plate advisor: eksperimen, bisa nambah biaya
    ('g8-prompt', 'G', 'Ini prompt yang', 1256),             # T38 prompt manajer diketik
    ('g8-hub', 'G', 'nah dengan begini', 1274),              # T38 hub: Fable manajer → sub agent Sonnet/Opus
    ('a8-kuota', 'A', 'utamanya tetap bersih', 1283),      # T38 muka: kepintaran Fable, kuota hampir gak kepakai
    ('w8-projects', 'G', 'fitur ini versi resmi', 1293),     # T39 plate Projects: beta di 5 paket, bertahap
    ('g8-thread', 'G', 'Kamu cukup mengobrol', 1305),        # T39 percakapan utama → thread di bawahnya
    ('a8-sesi', 'A', 'jadi kalau kamu pusing', 1322),        # T39 muka: 20 sesi → 2–3 sesi
    ('g8-recap', 'G', 'Oke teman-teman jadi', 1331),         # penutup: 4 level
    ('a8-mulai', 'A', 'Kamu nggak perlu pasang', 1346),      # penutup muka: mulai 3 trik level 1 + ingat trik 11
    ('g8-cta', 'G', 'Terus tulis di kolom', 1356),           # CTA komentar + like/subscribe + kartu akhir (ditahan s.d. 1371,1)
]
