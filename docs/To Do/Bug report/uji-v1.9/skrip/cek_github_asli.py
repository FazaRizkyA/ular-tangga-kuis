"""Uji CekPembaruan ke GitHub sungguhan (butuh internet) + tangkapan layar pop-up.

Jalankan dari folder source_code:  python "docs/To Do/Bug report/uji-v1.9/skrip/cek_github_asli.py" <folder_gambar>
"""
import os
import sys
import time

AKAR = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", "..", "..", ".."))
sys.path.insert(0, AKAR)
os.chdir(AKAR)
from pembaruan import CekPembaruan  # noqa: E402

for versi in ("1.9", "1.8", "1.7"):
    c = CekPembaruan(versi)
    t0 = time.time()
    c.mulai()
    c.tunggu(10)
    print(f"terpasang {versi}: selesai={c.selesai} ada_pembaruan={c.ada_pembaruan} "
          f"github={c.versi_github} pesan='{c.pesan}' ({time.time() - t0:.2f} s)")

# offline palsu: alamat yang tidak ada
import pembaruan  # noqa: E402

c = CekPembaruan("1.9", ambil=lambda v: pembaruan.ambil_dari_github(v, url="https://alamat-tidak-ada.invalid/x", batas_waktu=3))
c.mulai()
c.tunggu(10)
print(f"alamat tidak ada: selesai={c.selesai} ada_pembaruan={c.ada_pembaruan} pesan='{c.pesan}'")

# tangkapan layar pop-up lewat App: anggap versi terpasang 1.7, cek GitHub sungguhan
os.environ["SDL_VIDEODRIVER"] = "dummy"
os.environ["SDL_AUDIODRIVER"] = "dummy"
os.environ["UTK_CEK_PEMBARUAN"] = "1"
import config  # noqa: E402

config.VERSI = "1.7"
import main as M  # noqa: E402

M.VERSI = "1.7"
import pygame  # noqa: E402

app = M.App()
app.cek_pembaruan = CekPembaruan("1.7")
app.cek_pembaruan.mulai()
t0 = time.time()
while not app.dialog_pembaruan and time.time() - t0 < 10:
    app.update(1 / 30)
    app.render()
    time.sleep(1 / 30)
print("pop-up muncul setelah", round(time.time() - t0, 2), "detik:", app.dialog_pembaruan)
for _ in range(20):
    app.update(1 / 30)
app.render()
pygame.image.save(app.canvas.p, os.path.join(sys.argv[1], "popup_pembaruan.png"))
