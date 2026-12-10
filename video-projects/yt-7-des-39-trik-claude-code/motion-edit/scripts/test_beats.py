import sys; sys.path.insert(0, 'scripts')
from core import at
from kit import *
b = chapter('t-ch1', 92.9, 96.2, 1, 'Kasih kerjaan\nyang [lebih besar]', t_title=94.2)
b.build()
b = chapter('t-ch12', 979.7, 987.6, 12, 'Pakai [project]\nbuat tugas besar')
b.build()
b = Board('t-b10', 96.2, 108.5)
t = 96.4
b.title('Cara pakai AI [setahun lalu]', t)
c1 = b.card(84, 240, 520, 300, f'<div class="k">TUGAS</div><div class="h" style="margin-top:10px">Kecil-kecil</div>'
            '<div class="p" style="margin-top:14px">Ganti nama file<br>Rapihin satu paragraf<br>Bikin satu judul</div>', t=at('Tugasnya kecil-kecil', 96))
c2 = b.card(640, 240, 520, 300, f'<div class="ic" style="width:84px;height:84px">{icon("eye", 46)}</div><div class="h" style="margin-top:22px">Diawasin terus</div>'
            '<div class="p" style="margin-top:10px">Perintah satu langkah demi satu langkah</div>', t=at('terus diawasin', 96))
b.on(c2, at('satu langkah demi', 96))
b.pill('Model lama masih sering salah', 84, 600, t=at('model lama', 96), cls='bad', ic='alert')
b.build()
