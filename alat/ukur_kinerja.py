"""Mengukur waktu per frame tiap layar game (update + render + tampil ke layar).

Jalankan dari folder source_code:
    python alat/ukur_kinerja.py pc              (PC layar penuh 1920x1080, skala 1,5)
    python alat/ukur_kinerja.py 2400x1080       (emulasi Android, ukuran layar HP)
    python alat/ukur_kinerja.py 2400x1080 profil   (+ 15 fungsi terberat saat bermain)

Angka di laptop lebih cepat dari HP sungguhan (CPU HP kira-kira 3-5x lebih lambat),
jadi yang penting adalah PERBANDINGAN sebelum vs sesudah optimasi.
"""
import cProfile
import io
import os
import pstats
import statistics
import sys
import time

AKAR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, AKAR)
os.chdir(AKAR)
TARGET = sys.argv[1] if len(sys.argv) > 1 else "pc"
PROFIL = "profil" in sys.argv
if TARGET != "gpu":  # "gpu" = jendela sungguhan dengan jalur GPU PC (jendela muncul sebentar)
    os.environ["SDL_VIDEODRIVER"] = "dummy"
os.environ["SDL_AUDIODRIVER"] = "dummy"
if TARGET == "gpu":
    pass
elif TARGET == "pc":
    os.environ.setdefault("UTK_SKALA", "1.5")
else:
    os.environ["ANDROID_ARGUMENT"] = "1"

import pygame  # noqa: E402

if TARGET not in ("pc", "gpu"):
    LW, LH = (int(v) for v in TARGET.lower().split("x"))
    pygame.display.init()
    _asli = pygame.display.set_mode
    # flag FULLSCREEN dibuang: driver dummy mengabaikan ukuran bila diberi FULLSCREEN
    pygame.display.set_mode = lambda ukuran=(0, 0), *a, **k: _asli((LW, LH) if tuple(ukuran) == (0, 0) else ukuran)

import random  # noqa: E402
import main as M  # noqa: E402
from game import MENJAWAB, MENUNGGU_DADU  # noqa: E402

random.seed(7)
app = M.App()
DT = 1 / 60


def satu_frame():
    t0 = time.perf_counter()
    app.update(DT)
    app.render()
    app._App__tampilkan()
    return (time.perf_counter() - t0) * 1000


def ukur(nama, n=90, syarat=None):
    for _ in range(5):
        satu_frame()
    waktu = []
    for _ in range(n):
        if syarat and not syarat():
            break
        waktu.append(satu_frame())
    if not waktu:
        print(f"{nama:<28} (tidak terukur)")
        return None
    rata = statistics.mean(waktu)
    p95 = sorted(waktu)[int(len(waktu) * 0.95) - 1] if len(waktu) > 1 else waktu[0]
    print(f"{nama:<28} rata {rata:6.2f} ms   p95 {p95:6.2f} ms   ~{1000 / rata:5.0f} FPS   ({len(waktu)} frame)")
    return rata


def klik(r):
    p = r.center
    app.handle_event(pygame.event.Event(pygame.MOUSEBUTTONDOWN, button=1,
                                        pos=(int(p[0] * app.skala + app.geser[0]), int(p[1] * app.skala + app.geser[1]))))


print(f"Target: {TARGET}  | kanvas fisik {app.canvas.p.get_size()}  | skala {app.skala_render:.3f}  | versi {M.VERSI}")
hasil = {}
hasil["menu"] = ukur("Menu utama")
klik(app.t_mulai.rect)
hasil["setup"] = ukur("Daftar pemain (setup)")
app.jumlah = 4
app.kesulitan = "Sulit"
klik(app.t_mulai_main.rect)
gm = app.gm


def giliran_manusia_menjawab():
    for _ in range(4000):
        if gm.state == MENJAWAB and not gm.pemain_aktif.is_bot() and app.anim is None:
            return True
        if gm.state == MENUNGGU_DADU and app.anim is None:
            app._App__coba_kocok()
        app.update(0.05)
    return False


giliran_manusia_menjawab()
profiler = cProfile.Profile() if PROFIL else None
if profiler:
    profiler.enable()
app.t_geser_soal = 1.0
hasil["main"] = ukur("Bermain (menunggu jawaban)", n=150)
app._App__jawab(gm.soal_aktif.kunci)
for _ in range(200):
    if gm.state == MENUNGGU_DADU:
        break
    app.update(0.05)
app._App__coba_kocok()
hasil["dadu"] = ukur("Dadu 3D berguling", n=80, syarat=lambda: app.anim is not None and app.anim.get("fase") == "dadu")
hasil["jalan"] = ukur("Bidak berjalan", n=60, syarat=lambda: app.anim is not None)
if profiler:
    profiler.disable()
gm.pemain[0].pindah_ke(64)
gm.pemain[0].tandai_menang()
gm._GameManager__pemenang = gm.pemain[0]
app.layar_aktif = "pemenang"
hasil["pemenang"] = ukur("Layar pemenang")
terukur = [v for v in hasil.values() if v]
print(f"{'RATA-RATA SEMUA LAYAR':<28} {statistics.mean(terukur):6.2f} ms")

if profiler:
    s = io.StringIO()
    pstats.Stats(profiler, stream=s).sort_stats("tottime").print_stats(15)
    print("\n15 fungsi terberat (waktu sendiri) saat bermain + dadu + bidak berjalan:")
    for baris in s.getvalue().splitlines():
        if baris.strip() and ("{" in baris or ".py:" in baris or "tottime" in baris):
            print("  " + baris.strip()[:150])
