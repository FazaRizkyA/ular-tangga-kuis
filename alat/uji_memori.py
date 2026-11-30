"""Uji ketahanan memori (v1.7): banyak permainan penuh lewat tampilan dalam SATU proses.

Cache gambar v1.7 (sprite panel, bohlam, teks soal) harus berbatas. Uji ini mencatat
memori proses tiap 10 permainan; memori boleh naik di awal (cache terisi) tetapi
tidak boleh terus membengkak.
Jalankan dari folder source_code:  python alat/uji_memori.py [jumlah_permainan] [pc|LxT]
"""
import ctypes
import os
import random
import sys

AKAR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, AKAR)
os.chdir(AKAR)
os.environ["SDL_VIDEODRIVER"] = "dummy"
os.environ["SDL_AUDIODRIVER"] = "dummy"
JUMLAH = int(sys.argv[1]) if len(sys.argv) > 1 else 60
LAYAR = sys.argv[2] if len(sys.argv) > 2 else "pc"
if LAYAR != "pc":
    os.environ["ANDROID_ARGUMENT"] = "1"
import pygame  # noqa: E402

if LAYAR != "pc":
    LW, LH = (int(v) for v in LAYAR.split("x"))
    pygame.display.init()
    _asli = pygame.display.set_mode
    pygame.display.set_mode = lambda ukuran=(0, 0), *a, **k: _asli((LW, LH) if tuple(ukuran) == (0, 0) else ukuran)
import main as M  # noqa: E402
import tampilan  # noqa: E402
from game import MENJAWAB, MENUNGGU_DADU  # noqa: E402


def memori_mb():
    """Working set proses dalam MB (Windows: K32GetProcessMemoryInfo; Linux: /proc). None bila tidak bisa diukur."""
    if os.name == "nt":
        from ctypes import wintypes

        class PMC(ctypes.Structure):
            _fields_ = [("cb", wintypes.DWORD), ("PageFaultCount", wintypes.DWORD),
                        ("PeakWorkingSetSize", ctypes.c_size_t), ("WorkingSetSize", ctypes.c_size_t),
                        ("QuotaPeakPagedPoolUsage", ctypes.c_size_t), ("QuotaPagedPoolUsage", ctypes.c_size_t),
                        ("QuotaPeakNonPagedPoolUsage", ctypes.c_size_t), ("QuotaNonPagedPoolUsage", ctypes.c_size_t),
                        ("PagefileUsage", ctypes.c_size_t), ("PeakPagefileUsage", ctypes.c_size_t)]
        k32 = ctypes.WinDLL("kernel32", use_last_error=True)
        k32.GetCurrentProcess.restype = wintypes.HANDLE
        k32.K32GetProcessMemoryInfo.argtypes = [wintypes.HANDLE, ctypes.POINTER(PMC), wintypes.DWORD]
        k32.K32GetProcessMemoryInfo.restype = wintypes.BOOL
        pmc = PMC()
        pmc.cb = ctypes.sizeof(PMC)
        if not k32.K32GetProcessMemoryInfo(k32.GetCurrentProcess(), ctypes.byref(pmc), pmc.cb):
            return None
        return pmc.WorkingSetSize / 2 ** 20
    try:
        with open("/proc/self/status") as f:
            for baris in f:
                if baris.startswith("VmRSS:"):
                    return int(baris.split()[1]) / 1024
    except OSError:
        pass
    return None


random.seed(11)
app = M.App()
catatan = []
for ronde in range(JUMLAH):
    app.layar_aktif = "setup"
    app.mode = "bot" if ronde % 2 else "pass"
    app._App__terapkan_mode()
    app.kesulitan = ["Mudah", "Sedang", "Sulit"][ronde % 3]
    app.kategori = ["Matematika", "Penjas Orkes", "Sejarah Indonesia", "Campuran"][(ronde // 3) % 4]
    app.jumlah = 2 + ronde % 3
    for i, k in enumerate(app.kolom_nama[:app.jumlah]):
        if k.bisa_diubah:
            k.teks = f"Siswa {i + 1}"
    app._App__mulai_permainan()
    assert app.layar_aktif == "main", app.pesan_error
    frame = 0
    while app.layar_aktif == "main" and frame < 300000:
        gm = app.gm
        p = gm.pemain_aktif
        if not p.is_bot():
            if gm.state == MENJAWAB:
                app._App__jawab(gm.soal_aktif.kunci if random.random() < 0.6 else random.choice("ABCD"))
            elif gm.state == MENUNGGU_DADU and app.anim is None:
                app._App__coba_kocok()
        app.update(1 / 20)
        if frame % 3 == 0:
            app.render()
        frame += 1
    assert app.layar_aktif == "pemenang", f"ronde {ronde} tidak selesai"
    app.render()
    if (ronde + 1) % 10 == 0:
        mb = memori_mb()
        if mb is None:
            sys.exit("GAGAL: memori proses tidak bisa diukur di sistem ini")
        catatan.append(mb)
        print(f"setelah {ronde + 1:3d} permainan: memori {mb:6.1f} MB, sprite di cache {len(tampilan._cache_sprite)}", flush=True)

if len(catatan) >= 3:
    naik = catatan[-1] - catatan[1]
    print(f"Kenaikan memori dari permainan ke-20 sampai akhir: {naik:+.1f} MB")
    print("LULUS: memori stabil" if naik < 60 else "PERHATIAN: memori terus naik")
print(f"SELESAI {JUMLAH} permainan tanpa crash")
sys.exit(0 if len(catatan) < 3 or naik < 60 else 1)
