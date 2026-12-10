# PLAN — rencana visual YT 7 DES 26 (39 trik Claude Code)

Waktu: `.venv/bin/python scripts/timeline.py`. Detik kata: `.venv/bin/python scripts/w.py A B`. Ucapan asli: `analysis/transcript-l3.txt`.
Rencana ini arah, bukan kurungan: ide yang lebih kuat boleh, asal nempel ke ucapan + fakta. Klaim angka WAJIB pakai plate sumber asli.

## Koordinator (tl_p0.py + beats_p0.py) — SUDAH
Kartu level `lv1` (59,7) `lv2` (446,9) `lv3` (674,5) `lv4` (1000,8), jembatan `g0-awas` (680,6–685,9), 39 kartu trik `k01`..`k39`
(mulai pas "trik ke-n" diucap). Kartu = G. Beat kamu ngisi sela di antara kartu itu, di dalam rentang waktumu.

## Pembagian agen (rentang = detik absolut; beat pertama/terakhir kamu nempel ke kartu koordinator)
| Agen | File | Rentang | Isi |
|---|---|---|---|
| 1 | tl_p1 / beats_p1 | 0 → k03 (151,0) | pembuka (0–59,7) + konten trik 1–2 (sesudah k01, k02) |
| 2 | tl_p2 / beats_p2 | k03 (151,0) → k06 (295,4) | trik 3, 4, 5 |
| 3 | tl_p3 / beats_p3 | k06 (295,4) → lv2 (446,9) | trik 6, 7, 8, 9, 10 |
| 4 | tl_p4 / beats_p4 | lv2 (446,9) → k16 (595,8) | trik 11, 12, 13, 14, 15 |
| 5 | tl_p5 / beats_p5 | k16 (595,8) → k23 (803,0) | trik 16, 17, 18, 19, 20, 21, 22 (lv3 + g0-awas punya koordinator) |
| 6 | tl_p6 / beats_p6 | k23 (803,0) → lv4 (1000,8) | trik 23–29 |
| 7 | tl_p7 / beats_p7 | lv4 (1000,8) → k35 (1182,8) | intro level 4 (mulai "Begini cara kerja" ±1008,9) + trik 30–34 |
| 8 | tl_p8 / beats_p8 | k35 (1182,8) → akhir (1371,1) | trik 35–39 + penutup (mulai "Oke teman-teman jadi itu tadi" 1331,7) + kartu akhir |

## Arah visual per trik (pilih pola Nate yang paling pas; variasikan, jangan pola yang sama 3× berturut)
**Pembuka (agen 1)** — a01 muka: "Hasilnya kadang bagus, kadang ngaco?" (kartu kaca kanan ✓ / ✗ gonta-ganti) · grafis: setup lama vs model baru
(kartu "saran lama" redup vs "model & fitur baru" nyala) · definisi Claude Code (hub: baca folder · bikin/edit file · jalanin perintah, logo Claude asli) ·
"39 trik, 4 level" = tangga/ isometrik 4 lapis LEVEL 1–4 nyala satu-satu pas disebut (pola 6) · muka: "ada yang ribet? level 2 cara paling gampang" +
chip "Saya pakai tiap hari buat automation".
**T1 auto mode**: alur langkah → (aman: langsung jalan) / (lainnya: dicek model AI kedua → setuju / blokir); Shift+Tab mockup; plate
claude.com/blog/auto-mode-default-in-claude-code stabilo 89% & ±14% (sumber: 13,6%) + hitungan "1 dari 10 lolos" + chip "/auto-mode-setup".
**T2 effort**: dial LOW·MEDIUM·HIGH·XHIGH·MAX (pola mirip g11-effort 15 NOV tapi jangan copy), medium nyala; daftar tugas ringan (email, rapikan file, slide) → medium; kuota bocor kalau kelewat tinggi.
**T3 context rot**: bar context ngisi token; plate boolean.ai/blog/context-rot-quantified (250 ribu token, turun ±15%); /clear & /rewind; skill = simpan pelajaran.
**T4 auto compact**: bar 1 juta token → batas lama hampir 1 juta vs baru ±400 ribu (plate docs model-config); `/autocompact` diketik; tukar untung-rugi (detail kebuang).
**T5 larangan**: NEVER / IMPORTANT kapital dicoret → "kasih alasan / tulis yang harus dilakuin" contoh "jangan pernah hapus file" → "tanya saya dulu sebelum hapus file"; pengaturan izin (gembok) → nyambung level 3.
**T6 kode menang**: plate arXiv 2610.30571 (40 project, 79/80, 91,4%); kalimat fix diketik di kotak `.prompt` (versi Indonesia di naskah) + CLAUDE.md global.
**T7 audit**: `/doctor prompt-audit` ngecek CLAUDE.md, skill, agen → kartu "basi" dibuang; plate blog Claude platform (biaya −9%, akurasi naik).
**T8 peta arah**: CLAUDE.md isi folder/teknologi (dicoret, "Claude bisa baca sendiri") vs peta: catatan bisnis → folder, aset brand → folder, transkrip video → folder.
**T9 data**: web search (lambat, data tipis) vs konektor ke Google Drive / spreadsheet / database (hub), "data bagus masuk → hasil bagus keluar".
**T10 riwayat**: 30 hari → `cleanupPeriodDays` (plate settings docs), Claude baca percakapan sebulan → pola yang diulang ("Jangan timpa kerjaan sesi yang lain") → jadi skill/aturan.
**T11 docs**: buku panduan resmi → Claude jelasin + pasangin. **T12**: kalimat "Tanya saya terus sampai kamu 95% yakin…" di kotak prompt; skill Grill Me / Grill With Docs (plate github mattpocock/skills).
**T13**: 3 kartu rencana dari sudut pandang beda (pemilik bisnis, pelanggan, investor) → satu dipilih "paling mungkin berhasil + kenapa".
**T14 be ambitious**: versi minimal vs versi lengkap halaman pengaturan (kosong, pesan error, tombol simpan yang beneran nyimpan) — ILUSTRASI.
**T15**: kalimat owner/maintainer (Inggris persis) + terjemahan; plate panduan prompting Fable 5.2: <10% → ±75%, token +70–80%; "jangan buat perbaikan kecil".
**T16**: "Kenapa kamu gak bisa nemuin itu tanpa saya?" → Claude telusur ulang → "update instruksi" → bagian pelajaran di CLAUDE.md (1 baris per pelajaran).
**T17**: daftar langkah "install ini / buka pengaturan itu" → "Bisa kamu kerjain sendiri gak?" → "Iya, saya bisa ngerjain sendiri" (pola chat 7).
**T18 artifact**: Google Docs + kirim file bolak-balik ke grup WhatsApp (berantakan, v1 v2 v3) vs satu link claude.ai yang ikut update (dashboard/slide/tracker).
**T19 brief**: tujuan + hasil bagus + contoh bagus & jelek; 10 caption terbaik + caption sepi → panduan gaya nulis.
**T20 buktiin**: meteran 60–70% → kamu cek & ulang → 90%; "gimana saya ngecek manual? standar apa?" → Claude cek sendiri sampai lolos.
**T21**: video gak bisa ditonton → transkrip + kumpulan potongan gambar (contact sheet) + model lain (Gemini) → Claude nemu bagian aneh & benerin.
**T22**: `/code-review` agen baru tanpa lihat percakapan; plugin Codex resmi OpenAI (plate github.com/openai/codex-plugin-cc) `/codex:review`; Dika improvisasi
"saya pakai Codex review kerjaan Claude, kadang sebaliknya" → dua agen saling review (ikon dua arah).
**T23 /ship**: pipa: simpan perubahan → kirim ke GitHub → pull request → review & pantau → benerin cek gagal → jawab komentar → [MERGE = nunggu kamu]
(kecuali auto-merge nyala). Plate docs ship-command.
**T24 panel penilai**: 4 sub agent: pelanggan ideal, orang skeptis, pesaing, bukan pelanggan (yang terakhir nyala "nangkep yang kelewat").
**T25**: 3 sub agent login user A / user B / admin → A coba baca data B → bukti celah → benerin sekaligus.
**T26**: prompt state machine diketik + diagram kondisi aplikasi (loading, setengah jalan di pembayaran, error) dengan kondisi tak terencana nyala bug.
**T27**: analogi kartu kredit ke karyawan baru (ILUSTRASI), deny rules di pengaturan, API key terbatas (draf email ✓ kirim ✗), arsip bukan hapus.
**T28 skill**: skill = cuma prompt; scan isi skill → tandain instruksi tersembunyi + link mencurigakan → versi bersih; "Jadiin ini skill".
**T29 audit**: kalender 3 bulan; salin setup ke tempat aman → Claude (dan Codex) baca docs + folder → laporan audit.
**Intro level 4**: engineer Anthropic = manajer banyak sesi; plate pragmaticengineer (±2.500/hari Mei → >30.000/hari September) + hitungan angka.
**T30 folder induk**: satu folder isi skill, pengaturan, catatan bisnis, project → GitHub (riwayat perubahan); project klien dipisah (gembok).
**T31 cache**: tiap pesan baca ulang percakapan; cache 1 jam (plate docs prompt-caching, syarat kuota paket); $3,5 dari nol vs ±8 sen pakai cache (label CONTOH hitungan).
**T32 mod**: mod ngubah tampilan & perilaku Claude Code (plate docs mods overview); contoh mod penjaga cache + sisa waktu cache (ILUSTRASI).
**T33 serah terima**: catatan (yang udah dikerjain, yang diputusin, langkah berikutnya) → sesi baru; banding auto compact (tugas ditinggal) vs serah terima (kamu nyetir).
**T34**: `/background`, `claude agents` (agent view: jalan / nunggu kamu / selesai), `/fork` cabang + salinan kode sendiri, sesi saling kirim pesan.
**T35 /goal**: garis finis "semua tes lolos & build bersih" + model terpisah ngecek tiap putaran (loop).
**T36**: ultracode / workflow → puluhan sampai ratusan agen; contoh video 20 menit dipecah per 1 menit → 20 agen sekaligus.
**T37 /advisor fable**: model biasa kerja; Fable dikonsultasi di 3 momen (sebelum milih rencana, error berulang, sebelum bilang selesai); badge "eksperimen · bisa nambah biaya".
**T38**: prompt "Kamu manajer project ini…" diketik + Fable di tengah ngatur sub agent (Sonnet/Opus) — hub orbit.
**T39 Projects**: satu percakapan utama → beberapa thread di bawahnya; beta di Pro, Max, Ultra, Team, Enterprise; 20 sesi → 2–3 sesi.
**Penutup (agen 8)**: 4 level rangkuman (tangga nyala) → "Mulai dari 3 trik di level 1" → "Bingung? Ingat trik 11: suruh Claude jelasin & pasangin" →
CTA kartu "Tulis di komentar: trik nomor berapa yang paling kepakai?" + like & subscribe → kartu akhir lockup DIGIFANA (`assets/img/` belum ada logo; pakai
teks "digifana" Outfit 500 + aksen titik) ditahan sampai 1371,1 (raw habis 1367,1, layar diam 4 dtk).

## Daftar sumber (dari naskah cek fakta, dicek 6 Des 2026)
- T1 https://claude.com/blog/auto-mode-default-in-claude-code (89% vs 13,6%, 1.053 penguji; bawaan sejak 14 Agu 2026; /auto-mode-setup)
- T2/T4 https://code.claude.com/docs/en/model-config (effort bawaan medium di model 5.x; auto compact 400 ribu, /autocompact, autoCompactWindow)
- T3 https://www.boolean.ai/blog/context-rot-quantified (Boolean AI, 15 Sep 2026; 0,50 → 0,425 = turun relatif 15%)
- T5 https://code.claude.com/docs/en/best-practices · T6 https://arxiv.org/abs/2610.30571 (Xu & Wu, 22 Okt 2026; 40 project, 320 percobaan, 79/80, 91,4% dari 4,2%)
- T7 https://claude.com/blog/reducing-cost-and-improving-performance-with-claude-platform (biaya ±9% turun, akurasi ±2 poin naik)
- T10 https://code.claude.com/docs/en/settings-reference (cleanupPeriodDays bawaan 30) · T12 https://github.com/mattpocock/skills
- T15 https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-fable-5-2 · T18 https://code.claude.com/docs/en/artifacts
- T22 https://github.com/openai/codex-plugin-cc · T23 https://code.claude.com/docs/en/ship-command (rilis v2.1.330, 20 Nov 2026)
- T26 https://x.com/kentcdodds/status/2119812466037428392 · Level 4 https://newsletter.pragmaticengineer.com/p/the-pulse-anthropic-builds-its-own
- T31 https://code.claude.com/docs/en/prompt-caching · T32 https://code.claude.com/docs/en/plugins/mods/overview · T34 https://code.claude.com/docs/en/agent-view
- T35 https://code.claude.com/docs/en/goal · T36 https://code.claude.com/docs/en/workflows · T37 https://code.claude.com/docs/en/advisor · T39 https://code.claude.com/docs/en/claude-projects
URL di atas belum tentu semuanya kebuka buat bot. Kalau gagal, coba versi `.md`, halaman induk docs, atau pakai grafis tanpa plate — jangan bikin tiruan halaman.
