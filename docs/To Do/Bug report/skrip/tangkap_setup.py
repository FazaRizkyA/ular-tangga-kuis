"""Tangkapan layar Setup: nama 'Bot 1' di mode VS BOT dan nama 50 huruf.
Jalankan:  python "docs/To Do/Bug report/skrip/tangkap_setup.py" <folder_keluaran>
"""
import os, sys
AKAR = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "..")); sys.path.insert(0, AKAR); os.chdir(AKAR)
os.environ["SDL_VIDEODRIVER"] = "dummy"; os.environ["SDL_AUDIODRIVER"] = "dummy"
OUT = sys.argv[1]
import pygame, main as M
app = M.App()
def K(k): app.handle_event(pygame.event.Event(pygame.KEYDOWN, key=k, mod=0, unicode="", scancode=0))
def T(t): app.handle_event(pygame.event.Event(pygame.TEXTINPUT, text=t))
def klik(r):
    p = r.center; app.handle_event(pygame.event.Event(pygame.MOUSEBUTTONDOWN, pos=(int(p[0]*app.skala+app.geser[0]), int(p[1]*app.skala+app.geser[1])), button=1))
app.render(); klik(app.t_mulai.rect); app.render()
klik(app.t_mode["bot"].rect); klik(app.kolom_nama[0].rect)
for _ in range(15): K(pygame.K_BACKSPACE)
T("Bot 1"); klik(app.t_mulai_main.rect); app.render()
pygame.image.save(app.canvas.p, f"{OUT}/setup_bot1.png")
klik(app.kolom_nama[0].rect)
for _ in range(15): K(pygame.K_BACKSPACE)
T("W" * 50); klik(app.t_mulai_main.rect); app.render(); pygame.image.save(app.canvas.p, f"{OUT}/setup_panjang.png")
for _ in range(60): K(pygame.K_BACKSPACE)
T("😀👍"); klik(app.t_mulai_main.rect); app.render(); pygame.image.save(app.canvas.p, f"{OUT}/game_emoji.png")
