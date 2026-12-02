"""Uji regresi antarmuka untuk temuan di docs/To Do/Bug report (BUG-1..5, AND-1..4).

Jalankan dari folder source_code:
    python alat/uji_antarmuka.py              (PC)
    python alat/uji_antarmuka.py 2400x1080    (emulasi Android, ukuran layar HP)
"""
import os
import sys

AKAR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, AKAR)
os.chdir(AKAR)
os.environ["SDL_VIDEODRIVER"] = "dummy"
os.environ["SDL_AUDIODRIVER"] = "dummy"
ANDROID = len(sys.argv) > 1
if ANDROID:
    os.environ["ANDROID_ARGUMENT"] = "1"

import pygame  # noqa: E402

if ANDROID:
    w, h = (int(v) for v in sys.argv[1].lower().split("x"))
    pygame.display.init()
    _asli = pygame.display.set_mode
    pygame.display.set_mode = lambda ukuran=(0, 0), *a, **k: _asli((w, h) if tuple(ukuran) == (0, 0) else ukuran, *a, **k)

import main as M  # noqa: E402
from game import MENJAWAB, MENUNGGU_DADU  # noqa: E402

gagal = 0


def cek(nama, ok, info=""):
    global gagal
    print(("LULUS " if ok else "GAGAL ") + nama + (f"  [{info}]" if info and not ok else ""))
    gagal += not ok


app = M.App()
tercatat = {}
_set_rect = pygame.key.set_text_input_rect
pygame.key.set_text_input_rect = lambda r: tercatat.__setitem__("rect", pygame.Rect(r)) or _set_rect(r)


def tombol(k):
    app.handle_event(pygame.event.Event(pygame.KEYDOWN, key=k, mod=0, unicode="", scancode=0))


def ketik(t):
    app.handle_event(pygame.event.Event(pygame.TEXTINPUT, text=t))


def klik(r, logis=None):
    p = logis or r.center
    pos = (int(p[0] * app.skala + app.geser[0]), int(p[1] * app.skala + app.geser[1]))
    app.handle_event(pygame.event.Event(pygame.MOUSEBUTTONDOWN, pos=pos, button=1))


def kosongkan(kolom):
    klik(kolom.rect)
    for _ in range(25):
        tombol(pygame.K_BACKSPACE)


app.render()
# AND-1: Back / Esc di Menu Utama -> dialog "TUTUP APLIKASI?"
tombol(pygame.K_AC_BACK)
cek("AND-1 Back di Menu memunculkan dialog tutup aplikasi", app.konfirmasi and app.berjalan)
app.render()
klik(app.t_batal.rect)
cek("AND-1 BATAL menutup dialog, aplikasi tetap berjalan", not app.konfirmasi and app.berjalan and app.layar_aktif == "menu")

# BUG-1: pemain 1 = "Bot 1" di mode VS BOT
klik(app.t_mulai.rect)
app.render()
klik(app.t_mode["bot"].rect)
kosongkan(app.kolom_nama[0])
ketik("Bot 1")
klik(app.t_mulai_main.rect)
k1, k2 = app.kolom_nama[0], app.kolom_nama[1]
cek("BUG-1 nama kembar dengan bot: error di kolom pemain 1 (bisa diketik)",
    app.layar_aktif == "setup" and k1.error == "Nama sudah dipakai" and not k2.error,
    f"{(k1.teks, k1.error)} {(k2.teks, k2.error)}")

# BUG-3: tempel 50 huruf sekaligus
kosongkan(k1)
ketik("A" * 50)
cek("BUG-3 tempel 50 huruf dipotong ke batas ketik 20", len(k1.teks) == k1.MAKS_KETIK, str(len(k1.teks)))

# BUG-2: nama lebar tidak keluar kolom (saat fokus dan tidak fokus)
kosongkan(k1)
ketik("W" * 20)
for fokus in (True, False):
    if not fokus:
        klik(app.t_kategori["Campuran"].rect)
    app.render()
    font = app.huruf.teks_tebal
    # yang digambar = teks yang muat di kolom; diperiksa lewat lebar maksimum
    muat = k1.rect.w - 30
    terlihat = k1.teks
    if font.size(terlihat)[0] > muat:
        if k1.fokus:
            while font.size(terlihat)[0] > muat:
                terlihat = terlihat[1:]
        else:
            terlihat = M.potong_teks(terlihat, font, muat)
    cek(f"BUG-2 nama 20 huruf W muat di kolom ({'fokus' if fokus else 'tidak fokus'})",
        font.size(terlihat)[0] <= muat and k1.fokus == fokus)

# BUG-4: emoji tidak masuk ke nama
kosongkan(k1)
ketik("Andi😀👍")
cek("BUG-4 emoji dibuang saat diketik", k1.teks == "Andi", repr(k1.teks))
ketik("ÄÖ ñ")
cek("BUG-4 huruf beraksen tetap diterima", k1.teks == "AndiÄÖ ñ", repr(k1.teks))
# BUG-4b: karakter BMP yang tidak ada di font (emoji BMP, Kiril, Han, Arab) juga dibuang
kosongkan(k1)
ketik("A❤️☺✌⭐Сергей李华ض")
cek("BUG-4b emoji BMP, Kiril, Han, Arab dibuang", k1.teks == "A", repr(k1.teks))
kosongkan(k1)
ketik("éñÄßΩ€")
cek("BUG-4b huruf Latin beraksen, ß, Ω, € tetap diterima", k1.teks == "éñÄßΩ€", repr(k1.teks))
k1.teks = "😀"
klik(app.t_mulai_main.rect)
cek("BUG-4 nama berisi huruf tak didukung ditolak validasi", app.layar_aktif == "setup" and bool(k1.error), k1.error)

# AND-3: posisi panel keyboard dalam piksel layar
klik(k1.rect)
r = tercatat.get("rect")
s_, gx_, gy_ = app.skala, app.geser[0], app.geser[1]
if app.mode_scaled:  # v1.7: SDL memperbesar layar logis; acuannya ukuran jendela asli
    lw_, lh_ = pygame.display.get_window_size()
    s_ = min(lw_ / M.LEBAR, lh_ / M.TINGGI)
    gx_, gy_ = (lw_ - M.LEBAR * s_) / 2, (lh_ - M.TINGGI * s_) / 2
harapan = pygame.Rect(round(k1.rect.x * s_ + gx_), round(k1.rect.y * s_ + gy_), round(k1.rect.w * s_), round(k1.rect.h * s_))
cek("AND-3 set_text_input_rect memakai piksel layar", r == harapan, f"{r} vs {harapan}")

# mulai main dengan nama 12 huruf lebar
kosongkan(k1)
ketik("W" * 12)
klik(app.t_mulai_main.rect)
cek("nama 12 huruf W diterima, permainan dimulai", app.layar_aktif == "main", app.pesan_error)
app.render()

# AND-2: area sentuh tombol SUARA & jawaban lebih besar dari gambarnya
suara0 = app.suara.aktif
klik(None, (app.t_suara.x - 8, app.t_suara.centery))
cek("AND-2 ketukan 8 px di kiri tombol SUARA tetap kena", app.suara.aktif != suara0)
gm = app.gm
if gm.state == MENJAWAB and not gm.pemain_aktif.is_bot():
    ra = app.t_jawab["A"]
    klik(None, (ra.centerx, ra.bottom + 2))
    cek("AND-2 ketukan di celah bawah tombol A tetap memilih A", gm.jawaban_terakhir == "A", str(gm.jawaban_terakhir))

# AND-4: diminimalkan lalu dibuka lagi
gm = app.gm
for _ in range(200):
    if gm.state == MENJAWAB:
        break
    app.update(0.05)
s0 = gm.sisa_waktu
app.handle_event(pygame.event.Event(M.APP_KE_LATAR[0]))  # pygame 2.1 tidak punya nama konstantanya
for _ in range(100):
    app.update(0.05)
cek("AND-4 waktu soal berhenti saat aplikasi di latar belakang", gm.sisa_waktu == s0, f"{s0} -> {gm.sisa_waktu}")
app.handle_event(pygame.event.Event(M.APP_KE_DEPAN))
try:
    app.update(0.05)
    app.render()
    ok = not app.di_latar
except Exception as e:  # noqa: BLE001
    ok = False
    print(e)
cek("AND-4 setelah dibuka lagi, game lanjut digambar tanpa error", ok)

# AND-4b: event bernomor mentah SDL (cara pygame 2.1.0 di APK menerimanya)
app.handle_event(pygame.event.Event(0x103))
cek("AND-4b event mentah 0x103 (masuk latar) dikenali", app.di_latar)
app.handle_event(pygame.event.Event(0x106))
cek("AND-4b event mentah 0x106 (kembali) dikenali", not app.di_latar)

# BUG-6: ketukan di tepi atas kartu pemain 2 tidak mengubah suara
suara0 = app.suara.aktif
lebar_kartu = (M.R_SKOR.w - 24 - 8) // 2
x_kartu2 = M.R_SKOR.x + 12 + lebar_kartu + 8 + lebar_kartu // 2
klik(None, (x_kartu2, M.R_SKOR.y + 32))
cek("BUG-6 ketukan di tepi atas kartu pemain 2 tidak mengubah suara", app.suara.aktif == suara0)
klik(None, (app.t_suara.centerx, app.t_suara.y - 10))
cek("BUG-6 ketukan sedikit di atas tombol SUARA tetap kena", app.suara.aktif != suara0)

# BUG-7: saat kartu soal meluncur masuk, ketukan pada tombol yang TERLIHAT tetap kena
for _ in range(3000):
    if gm.state == MENJAWAB and not gm.pemain_aktif.is_bot():
        break
    if gm.state == MENUNGGU_DADU and not gm.pemain_aktif.is_bot() and app.anim is None:
        app._App__coba_kocok()
    app.update(0.05)
if gm.state == MENJAWAB and not gm.pemain_aktif.is_bot():
    app.t_geser_soal = 0.0  # awal animasi: tombol digambar bergeser 40 px ke kanan
    rb = app.t_jawab["B"]
    klik(None, (rb.right + 30, rb.centery))
    cek("BUG-7 ketukan di sisi kanan tombol B yang sedang bergeser memilih B", gm.jawaban_terakhir == "B",
        str(gm.jawaban_terakhir))
else:
    cek("BUG-7 giliran pemain manusia tercapai", False, gm.state)

# BUG-8 (v1.7): F11 / Alt+Enter tidak boleh membuat error, berapa kali pun ditekan
gm = app.gm
try:
    for _ in range(4):
        tombol(pygame.K_F11)
        app.handle_event(pygame.event.Event(pygame.KEYDOWN, key=pygame.K_RETURN, mod=pygame.KMOD_ALT, unicode="", scancode=0))
    app.update(0.05)
    app.render()
    ok = True
except Exception as e:  # noqa: BLE001
    ok = False
    print(e)
cek("BUG-8 F11 dan Alt+Enter berkali-kali tidak membuat error", ok and app.gm is gm)

# BUG-9 (v1.7): semua teks riwayat (termasuk naik tangga / turun ular) memakai huruf yang ada di font
from pemain import Pemain  # noqa: E402
from petak import PetakTangga, PetakUlar  # noqa: E402

uji_p = Pemain("Uji", (0, 0, 0), 1)
uji_p.pindah_ke(6)
contoh = [PetakTangga(6, 0, 0, 10, 21).efek(uji_p)]
uji_p.pindah_ke(34)
contoh.append(PetakUlar(34, 0, 0, 10, 16).efek(uji_p))
teks_log = [str(baris[1]) for baris in gm.log] + contoh
hilang = sorted({ch for t in teks_log for ch in t if ch != " " and not app.huruf.teks_tebal.punya_huruf(ch)})
cek("BUG-9 teks riwayat (naik tangga / turun ular) hanya memakai huruf yang ada di font", not hilang, str(hilang))

# BUG-5: peringkat - nama 12 huruf W tidak menabrak kolom PETAK
p = gm.pemain[0]
p.pindah_ke(64)
p.tandai_menang()
app.layar_aktif = "pemenang"
gm._GameManager__pemenang = p
app.render()
font = app.huruf.teks_tebal
batas = 500 - 150 - 34 - 112  # lebar kolom nama di tabel peringkat
tampil = M.potong_teks(p.nama, font, batas)
cek("BUG-5 nama di tabel peringkat tidak melewati kolom PETAK", font.size(tampil)[0] <= batas)

# v1.9: pop-up versi baru (GitHub diganti data palsu, tanpa internet)
from pembaruan import CekPembaruan  # noqa: E402

dibuka = []
M.buka_halaman = lambda *a: dibuka.append(True) or True
cek("UPD tes tidak menyentuh internet (driver dummy)", app.cek_pembaruan is None)


def pasang_cek(tag):
    app.cek_pembaruan = CekPembaruan(M.VERSI, ambil=lambda _v: '{"tag_name": "%s"}' % tag)
    app.cek_pembaruan.cek()
    app.dialog_pembaruan = app.pembaruan_ditutup = False


pasang_cek("v99.0")
app.layar_aktif = "main"
app.update(0.05)
cek("UPD versi baru ditemukan saat bermain: pop-up tidak memotong permainan", not app.dialog_pembaruan)
app.gm = None
app.layar_aktif = "menu"
app.update(0.05)
app.render()
cek("UPD versi lebih baru di GitHub: pop-up muncul di Menu Utama", app.dialog_pembaruan)
klik(app.t_mulai.rect)
cek("UPD ketukan MULAI tepat saat pop-up muncul tidak menekan UNDUH",
    app.layar_aktif == "menu" and app.dialog_pembaruan and not dibuka)
app.update(0.7)
klik(app.t_keluar.rect)
klik(app.t_cara.rect)
cek("UPD tombol KELUAR / CARA BERMAIN di belakang pop-up tidak bisa diketuk",
    app.berjalan and app.layar_aktif == "menu" and app.dialog_pembaruan)
klik(app.t_nanti.rect)
app.update(0.05)
cek("UPD NANTI menutup pop-up dan tidak muncul lagi", not app.dialog_pembaruan and not dibuka)
pasang_cek("v99.0")
app.update(0.05)
app.update(0.7)
app.render()
klik(app.t_unduh.rect)
cek("UPD UNDUH membuka halaman Releases lalu menutup pop-up", dibuka and not app.dialog_pembaruan)
pasang_cek("v99.0")
app.update(0.05)
tombol(pygame.K_AC_BACK)
cek("UPD Back menutup pop-up (bukan dialog tutup aplikasi)", not app.dialog_pembaruan and not app.konfirmasi and app.berjalan)
for tag in (f"v{M.VERSI}", "v1.0", "bukan-versi"):
    pasang_cek(tag)
    app.update(0.05)
    app.render()
    if app.dialog_pembaruan:
        break
cek("UPD versi sama / lebih lama / tidak dikenali: pop-up tidak muncul", not app.dialog_pembaruan)

print(f"\n{'SEMUA LULUS' if not gagal else f'{gagal} GAGAL'} ({'Android ' + sys.argv[1] if ANDROID else 'PC'})")
sys.exit(1 if gagal else 0)
