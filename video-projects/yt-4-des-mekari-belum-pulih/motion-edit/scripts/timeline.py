#!/usr/bin/env python3
"""Tabel beat 4 DES VID 1 (YT insiden Mekari): (id, mode, frasa pembuka, after) -> batas beat = at(frasa) - LEAD. Beat berakhir di awal beat berikutnya.
mode: A = muka penuh + overlay (kata raksasa di BELAKANG kepala via matte = kelas .Lm), G = grafis penuh latar tirai krom (gaya edit premium)."""
import json
from core import at, TOTAL_OUT, P

LEAD = 0.18
S = [
    # PEMBUKA — cold open dua admin
    ('a01-hr', 'A', None, 0),
    ('g02-gagal', 'G', 'Kamu buka aplikasi penggajian', 4),
    ('g03-cs', 'G', 'Di hari yang sama, di kantor', 10),
    ('a04-maint', 'A', 'Yang muncul di layar itu', 18),
    ('g05-judul', 'G', 'Dua admin ini pakai aplikasi', 21),
    ('g06-mekari', 'G', 'Mekari itu adalah perusahaan Indonesia', 26),
    ('a07-serangan', 'A', 'Ternyata, tulisan maintenance tadi', 37),
    ('g08-status', 'G', 'Dan sampai tanggal 3 Desember', 43),
    # BABAK 1 — Selasa 24 Nov
    ('g09-babak1', 'G', 'Ceritanya itu dimulai di hari', 48),
    ('g10-email', 'G', 'Hari itu, Mekari ingin mengirim', 51),
    ('a11-tgl25', 'A', 'Tapi masalahnya kemudian muncul', 61),
    ('g12-jadwal', 'G', 'Gaji yang jadwal sayatnya', 67),
    ('a13-biasa', 'A', 'Jadi waktu itu banyak orang', 75),
    # BABAK 2 — Rabu 25 Nov
    ('g14-babak2', 'G', 'Kemudian di Rabu pagi', 79),
    ('g15-keluhan', 'G', 'Keluhan mulai rame', 83),
    ('g16-surat', 'G', 'Kemudian Rabu siang, CEO', 88),
    ('g17-pihak3', 'G', 'Nah pihak ketiga itu maksudnya', 101),
    ('a18-ig', 'A', 'Dan hari itu juga lewat Instagram', 108),
    ('g19-lima', 'G', 'Lima aplikasi langsung ditutup', 114),
    ('a20-berubah', 'A', 'Dan di titik ini, ceritanya', 124),
    # BABAK 3 — 26–30 Nov
    ('g21-malware', 'G', 'Terus, di Kamis Pagi', 131),
    ('g22-matikan', 'G', 'Macari juga bilang, sejak', 139),
    ('a23-keputusan', 'A', 'Terus Macari mengambil keputusan', 145),
    ('g24-infra', 'G', 'Mereka bangun infrastruktur baru', 150),
    ('g25-rumah', 'G', 'Gampangnya tuh begini', 154),
    ('a26-lambat', 'A', 'Cara ini aman, tapi', 170),
    ('g27-bssn', 'G', 'Jumat, tanggal 27', 172),
    ('g28-senin', 'G', 'Senin, tanggal 30', 178),
    # BABAK 4 — hari ini
    ('a29-hariini', 'A', 'Sekarang kita lompat ke hari', 185),
    ('g30-status', 'G', 'Pertanggal 3 Desember', 187),
    ('g31-qontak', 'G', 'Kalau kamu pakai kontak', 198),
    ('a32-lama', 'A', 'Terus kenapa kok ini lama', 206),
    ('g33-alasan1', 'G', 'Pertama, Mekari gak benerin', 211),
    ('g34-alasan2', 'G', 'Kemudian yang kedua, produk', 221),
    ('g35-alasan3', 'G', 'Ketiga, investigasi forensiknya', 236),
    ('g36-tanya', 'G', 'Makanya ada 3 pertanyaan', 254),
    ('a37-hoaks', 'A', 'Jadi kalau misalkan belum ada', 264),
    # BAGIAN 5 — yang harus dilakukan pengguna
    ('g38-3hal', 'G', 'Kalau misalkan kamu atau kantor', 269),
    ('g39-langkah1', 'G', 'Pertama, hapus change browser', 273),
    ('g40-langkah2', 'G', 'kedua, coba kamu cek ulang', 283),
    ('a41-penipuan', 'A', 'kemudian yang ketiga, ini yang', 292),
    ('g42-panduan', 'G', 'Mekari udah nyatain mereka', 299),
    # BAGIAN 6 — pelajaran pemilik bisnis
    ('g43-pelajaran', 'G', 'Kemudian terakhir', 308),
    ('a44-satujalan', 'A', 'Pelajaran pertama adalah jangan', 312),
    ('g45-numpuk', 'G', 'Kalau gaji, cat pelanggan', 326),
    ('g46-cadangan', 'G', 'Siapin rencana cadangan dari', 333),
    ('a47-kabari', 'A', 'Nah, pelajaran kedua adalah', 347),
    ('g48-hari1', 'G', 'di hari pertama yang dilihat', 351),
    ('a49-terbuka', 'A', 'Nah, menurut gua', 367),
    # PENUTUP
    ('g50-balik', 'G', 'Sekarang balik lagi ke admin', 376),
    ('a51-tanya', 'A', 'Jadi, minggu ini coba tanya', 387),
    ('g52-komen', 'G', 'Tulis di kolom komentar', 395),
    ('g53-end', 'G', 'Jangan lupa subscribe', 399),
]

def table():
    out = []
    for (i, m, ph, after) in S:
        t = 0.0 if ph is None else max(0.0, at(ph, after) - LEAD)
        out.append([i, m, round(t, 3)])
    res = {}
    for k, (i, m, t) in enumerate(out):
        t1 = out[k + 1][2] if k + 1 < len(out) else TOTAL_OUT
        assert t1 > t, (i, t, t1)
        res[i] = (t, t1, m)
    return res


TL = table()


def T(i):
    """(t0, t1) beat"""
    return TL[i][0], TL[i][1]


if __name__ == '__main__':
    tot = {'A': 0, 'G': 0}
    for i, (a, b, m) in TL.items():
        print(f'{i:18s} {m} {a:7.2f} → {b:7.2f}  ({b - a:5.1f} dtk)')
        tot[m] += b - a
    print({k: f'{v:.0f} dtk ({v / sum(tot.values()):.0%})' for k, v in tot.items()}, len(TL), 'beat')
    (P / 'analysis/timeline.json').write_text(json.dumps(TL, indent=1))
