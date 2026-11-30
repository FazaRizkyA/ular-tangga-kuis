import os, sys; AKAR = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "..", "..")); os.chdir(AKAR); sys.path.insert(0, AKAR)
os.environ.update(SDL_VIDEODRIVER="dummy", SDL_AUDIODRIVER="dummy", ANDROID_ARGUMENT="1")
import pygame, main as M
from game import MENJAWAB
app = M.App(); app.render()
app._App__mulai_permainan(); gm = app.gm
for nama, kode in [("konstanta pygame", getattr(pygame, "APP_WILLENTERBACKGROUND", None)), ("nomor SDL 0x103", 0x103)]:
    if kode is None:
        print(f"{nama}: TIDAK ADA di pygame {pygame.version.ver}"); continue
    s0 = gm.sisa_waktu
    app.handle_event(pygame.event.Event(kode))
    for _ in range(100): app.update(0.05)
    print(f"{nama} ({kode}): di_latar={app.di_latar}, waktu soal {s0:.1f} -> {gm.sisa_waktu:.1f} setelah 5 detik di latar")
    app.handle_event(pygame.event.Event(getattr(pygame, "APP_DIDENTERFOREGROUND", 0x106))); app.di_latar = False
