"""Tangkapan layar SESUDAH perbaikan (v1.5) untuk kasus yang sama dengan tangkap_setup.py & tangkap_nama.py.
Jalankan:  python "docs/To Do/Bug report/skrip/tangkap_sesudah.py" <folder_keluaran>
"""
import os, sys
AKAR = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "..")); sys.path.insert(0, AKAR); os.chdir(AKAR)
os.environ["SDL_VIDEODRIVER"] = "dummy"; os.environ["SDL_AUDIODRIVER"] = "dummy"
OUT = sys.argv[1]
import pygame, main as M
from game import SELESAI
app = M.App()
def K(k): app.handle_event(pygame.event.Event(pygame.KEYDOWN, key=k, mod=0, unicode="", scancode=0))
def T(t): app.handle_event(pygame.event.Event(pygame.TEXTINPUT, text=t))
def klik(r):
    p = r.center; app.handle_event(pygame.event.Event(pygame.MOUSEBUTTONDOWN, pos=(int(p[0]*app.skala+app.geser[0]), int(p[1]*app.skala+app.geser[1])), button=1))
def kosong(i):
    klik(app.kolom_nama[i].rect)
    for _ in range(25): K(pygame.K_BACKSPACE)
app.render(); klik(app.t_mulai.rect); app.render()
# BUG-1: 'Bot 1' di mode VS BOT -> error di kolom pemain 1
klik(app.t_mode["bot"].rect); kosong(0); T("Bot 1"); klik(app.t_mulai_main.rect); app.render()
pygame.image.save(app.canvas.p, f"{OUT}/sesudah_setup_bot1.png")
# BUG-2/3: tempel 50 huruf W -> dipotong 20, tidak keluar kolom
kosong(0); T("W" * 50); klik(app.t_mulai_main.rect); app.render()
pygame.image.save(app.canvas.p, f"{OUT}/sesudah_setup_panjang.png")
# BUG-4/5: nama lebar, emoji (dibuang), beraksen
klik(app.t_mode["pass"].rect); klik(app.t_jumlah[4].rect)
for i, nama in enumerate(["WWWWWWWWWWWW", "Budi😀👍", "MMMMMMMMMMMM", "ñandú-ÄÖ"]):
    kosong(i); T(nama)
app.render(); pygame.image.save(app.canvas.p, f"{OUT}/sesudah_setup_nama.png")
klik(app.t_mulai_main.rect); print(app.layar_aktif, [k.teks for k in app.kolom_nama])
app.update(0.1); app.render(); pygame.image.save(app.canvas.p, f"{OUT}/sesudah_game_nama.png")
gm = app.gm
gm.pemain[0].pindah_ke(64); gm.pemain[0].tandai_menang()
gm._GameManager__pemenang = gm.pemain[0]; gm._GameManager__state = SELESAI
app.layar_aktif = "pemenang"; app.render(); pygame.image.save(app.canvas.p, f"{OUT}/sesudah_menang_nama.png")
# AND-1: Back di menu
app.layar_aktif = "menu"; K(pygame.K_AC_BACK); app.render(); pygame.image.save(app.canvas.p, f"{OUT}/sesudah_back_menu.png")
