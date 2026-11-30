"""Tangkapan layar SESUDAH perbaikan v1.6: nama berisi emoji BMP / Kiril / Han (BUG-4b).
Jalankan:  python "docs/To Do/Bug report/uji-v1.6/skrip/tangkap_v16.py" <folder_keluaran>
"""
import os, sys
AKAR = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "..", "..")); sys.path.insert(0, AKAR); os.chdir(AKAR)
os.environ["SDL_VIDEODRIVER"] = "dummy"; os.environ["SDL_AUDIODRIVER"] = "dummy"
OUT = sys.argv[1]
import pygame, main as M
app = M.App()
def K(k): app.handle_event(pygame.event.Event(pygame.KEYDOWN, key=k, mod=0, unicode="", scancode=0))
def T(t): app.handle_event(pygame.event.Event(pygame.TEXTINPUT, text=t))
def klik(r):
    p = r.center; app.handle_event(pygame.event.Event(pygame.MOUSEBUTTONDOWN, pos=(int(p[0]*app.skala+app.geser[0]), int(p[1]*app.skala+app.geser[1])), button=1))
app.render(); klik(app.t_mulai.rect); app.render(); klik(app.t_jumlah[4].rect)
for i, nama in enumerate(["Ani❤️", "☺Budi✌", "СергейCitra", "李华Dewi⭐"]):
    klik(app.kolom_nama[i].rect)
    for _ in range(25): K(pygame.K_BACKSPACE)
    T(nama)
klik(app.t_kategori["Campuran"].rect); app.render()
pygame.image.save(app.canvas.p, f"{OUT}/sesudah_huruf_tanpa_glyph.png")
print([k.teks for k in app.kolom_nama])
klik(app.t_mulai_main.rect); app.update(0.1); app.render()
pygame.image.save(app.canvas.p, f"{OUT}/sesudah_huruf_tanpa_glyph_game.png")
