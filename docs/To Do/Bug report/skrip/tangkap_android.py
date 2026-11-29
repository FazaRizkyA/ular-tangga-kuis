"""Tangkapan layar game dalam emulasi Android + ukuran target sentuh dalam piksel fisik.
Jalankan:  python "docs/To Do/Bug report/skrip/tangkap_android.py" 2400x1080 <file.png>
"""
import os, sys
AKAR = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "..")); sys.path.insert(0, AKAR); os.chdir(AKAR)
os.environ["SDL_VIDEODRIVER"] = "dummy"; os.environ["SDL_AUDIODRIVER"] = "dummy"; os.environ["ANDROID_ARGUMENT"] = "1"
import pygame
LW, LH = map(int, sys.argv[1].split("x")); asli = pygame.display.set_mode
pygame.display.set_mode = lambda size=(0, 0), flags=0, *a, **k: asli((LW, LH) if tuple(size) == (0, 0) else size)
import main as M
app = M.App()
def klik(r):
    p = r.center; app.handle_event(pygame.event.Event(pygame.MOUSEBUTTONDOWN, pos=(int(p[0]*app.skala+app.geser[0]), int(p[1]*app.skala+app.geser[1])), button=1))
app.render(); klik(app.t_mulai.rect); app.render(); klik(app.t_mulai_main.rect)
for _ in range(10): app.update(0.1)
app.render(); pygame.display.flip()
pygame.image.save(app.window, sys.argv[2])
for nama, r in [("suara", app.t_suara), ("jawaban", app.t_jawab["A"]), ("kocok", app.t_kocok.rect), ("jumlah pemain", app.t_jumlah[2].rect)]:
    print(f"{nama}: {r.w*app.skala:.0f}x{r.h*app.skala:.0f} px fisik")
