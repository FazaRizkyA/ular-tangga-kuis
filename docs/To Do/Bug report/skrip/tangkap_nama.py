"""Tangkapan layar Setup/Game/Pemenang dengan nama lebar, emoji, dan huruf beraksen.
Jalankan:  python "docs/To Do/Bug report/skrip/tangkap_nama.py" <folder_keluaran>
"""
import os, sys
AKAR = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "..")); sys.path.insert(0, AKAR); os.chdir(AKAR)
os.environ["SDL_VIDEODRIVER"] = "dummy"; os.environ["SDL_AUDIODRIVER"] = "dummy"
OUT = sys.argv[1]
import pygame, main as M
from game import *
app = M.App()
def K(k): app.handle_event(pygame.event.Event(pygame.KEYDOWN, key=k, mod=0, unicode="", scancode=0))
def T(t): app.handle_event(pygame.event.Event(pygame.TEXTINPUT, text=t))
def klik(r):
    p = r.center; app.handle_event(pygame.event.Event(pygame.MOUSEBUTTONDOWN, pos=(int(p[0]*app.skala+app.geser[0]), int(p[1]*app.skala+app.geser[1])), button=1))
app.render(); klik(app.t_mulai.rect); app.render(); klik(app.t_jumlah[4].rect)
for i, nama in enumerate(["WWWWWWWWWWWW", "😀👍", "MMMMMMMMMMMM", "ñandú-ÄÖ"]):
    klik(app.kolom_nama[i].rect)
    for _ in range(15): K(pygame.K_BACKSPACE)
    T(nama)
app.render(); pygame.image.save(app.canvas.p, f"{OUT}/setup_nama.png")
klik(app.t_mulai_main.rect); print(app.layar_aktif, [k.error for k in app.kolom_nama])
app.update(0.1); app.render(); pygame.image.save(app.canvas.p, f"{OUT}/game_nama.png")
gm = app.gm
# paksa menang pemain 1
gm.pemain[0].pindah_ke(64); gm.pemain[0].tandai_menang()
gm._GameManager__pemenang = gm.pemain[0]; gm._GameManager__state = SELESAI
app.layar_aktif = "pemenang"; app.render(); pygame.image.save(app.canvas.p, f"{OUT}/menang_nama.png")
