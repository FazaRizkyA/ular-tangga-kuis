"""Fuzz pop-up versi baru (v1.9): ketukan & tombol acak sementara pop-up terus dimunculkan ulang.

Jalankan dari folder source_code:  python "docs/To Do/Bug report/uji-v1.9/skrip/fuzz_pembaruan.py" [pc|LxT] [frame]
"""
import os
import random
import sys

AKAR = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", "..", "..", ".."))
sys.path.insert(0, AKAR)
os.chdir(AKAR)
os.environ["SDL_VIDEODRIVER"] = "dummy"
os.environ["SDL_AUDIODRIVER"] = "dummy"
LAYAR = sys.argv[1] if len(sys.argv) > 1 else "pc"
FRAME = int(sys.argv[2]) if len(sys.argv) > 2 else 20000
if LAYAR != "pc":
    os.environ["ANDROID_ARGUMENT"] = "1"
import pygame  # noqa: E402

if LAYAR != "pc":
    LW, LH = (int(v) for v in LAYAR.split("x"))
    pygame.display.init()
    _asli = pygame.display.set_mode
    pygame.display.set_mode = lambda ukuran=(0, 0), *a, **k: _asli((LW, LH) if tuple(ukuran) == (0, 0) else ukuran)
import main as M  # noqa: E402
from pembaruan import CekPembaruan  # noqa: E402

random.seed(19)
dibuka = [0]
M.buka_halaman = lambda *a: dibuka.__setitem__(0, dibuka[0] + 1) or True
app = M.App()
app.cek_pembaruan = CekPembaruan(M.VERSI, ambil=lambda _v: '{"tag_name": "v99.0"}')
app.cek_pembaruan.cek()
tombol = [pygame.K_ESCAPE, pygame.K_AC_BACK, pygame.K_RETURN, pygame.K_SPACE, pygame.K_a, pygame.K_TAB, pygame.K_F11]
muncul = ditutup_dini = 0
for f in range(FRAME):
    if not app.berjalan:
        app.berjalan = True
    if not app.dialog_pembaruan and random.random() < 0.02:
        app.pembaruan_ditutup = False  # munculkan lagi
    sebelum = app.dialog_pembaruan
    r = random.random()
    if r < 0.5:
        rects = [app.t_nanti.rect, app.t_unduh.rect, app.t_mulai.rect, app.t_cara.rect, app.t_keluar.rect,
                 app.t_batal.rect, app.t_ya_keluar.rect]
        p = random.choice(rects).center if random.random() < 0.8 else (random.randint(-20, 1300), random.randint(-20, 740))
        pos = (int(p[0] * app.skala + app.geser[0]), int(p[1] * app.skala + app.geser[1]))
        app.handle_event(pygame.event.Event(pygame.MOUSEBUTTONDOWN, pos=pos, button=1))
    elif r < 0.7:
        app.handle_event(pygame.event.Event(pygame.KEYDOWN, key=random.choice(tombol), mod=0, unicode="", scancode=0))
    if random.random() < 0.05 and app.layar_aktif != "menu":
        app.gm = None
        app.layar_aktif = "menu"
    app.update(random.choice((0.016, 0.033, 0.1)))
    if app.dialog_pembaruan and not sebelum:
        muncul += 1
    if app.dialog_pembaruan and app.layar_aktif != "menu":
        sys.exit(f"GAGAL frame {f}: pop-up tampil di layar {app.layar_aktif}")
    if app.dialog_pembaruan and app.konfirmasi:
        sys.exit(f"GAGAL frame {f}: pop-up dan dialog keluar tampil bersamaan")
    if f % 3 == 0:
        app.render()
print(f"frames={FRAME} pop-up muncul {muncul} kali, halaman dibuka {dibuka[0]} kali")
print("Tanpa crash.")
