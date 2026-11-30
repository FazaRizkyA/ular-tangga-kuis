"""Kasus tepi untuk perbaikan v1.5.  python kasus_v15.py [pc|LxT]"""
import os, sys
AKAR = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "..", "..")); sys.path.insert(0, AKAR); os.chdir(AKAR)
os.environ.update(SDL_VIDEODRIVER="dummy", SDL_AUDIODRIVER="dummy")
UK = sys.argv[1] if len(sys.argv) > 1 and sys.argv[1] != "pc" else None
if UK: os.environ["ANDROID_ARGUMENT"] = "1"
import pygame
if UK:
    LW, LH = map(int, UK.split("x")); asli = pygame.display.set_mode
    pygame.display.set_mode = lambda size=(0, 0), flags=0, *a, **k: asli((LW, LH) if tuple(size) == (0, 0) else size)
import main as M
from game import MENJAWAB, HASIL_JAWABAN, MENUNGGU_DADU, BERGERAK
APP_BG, APP_FG = getattr(pygame, "APP_WILLENTERBACKGROUND", 0x103), getattr(pygame, "APP_DIDENTERFOREGROUND", 0x106)
hasil = []
def cek(nama, ok, info=""):
    hasil.append(ok); print(("LULUS " if ok else "GAGAL ") + nama + (f"  [{info}]" if info else ""))
app = M.App(); app.render()
def K(k): app.handle_event(pygame.event.Event(pygame.KEYDOWN, key=k, mod=0, unicode="", scancode=0))
def T(t): app.handle_event(pygame.event.Event(pygame.TEXTINPUT, text=t))
def ketuk(p):
    pos = (int(p[0] * app.skala + app.geser[0]), int(p[1] * app.skala + app.geser[1]))
    app.handle_event(pygame.event.Event(pygame.MOUSEBUTTONDOWN, pos=pos, button=1))
def isi(i, teks):
    ketuk(app.kolom_nama[i].rect.center)
    for _ in range(25): K(pygame.K_BACKSPACE)
    T(teks)
def ke_setup():
    app.layar_aktif = "menu"; app.konfirmasi = False; app.gm = None; app.render()
    ketuk(app.t_mulai.rect.center); app.render()

# --- AND-1: Back di menu
K(pygame.K_AC_BACK); a = app.konfirmasi
K(pygame.K_AC_BACK); b = app.konfirmasi
cek("AND-1 Back di menu membuka dialog, Back lagi menutupnya", a and not b)
K(pygame.K_AC_BACK); app.render(); ketuk(app.t_ya_keluar.rect.center)
cek("AND-1 Back lalu YA, KELUAR menutup aplikasi", app.berjalan is False); app.berjalan = True
K(pygame.K_ESCAPE); app.handle_event(pygame.event.Event(pygame.QUIT))
cek("QUIT (tutup jendela) saat dialog menu terbuka menutup aplikasi", app.berjalan is False); app.berjalan = True; app.konfirmasi = False

# --- BUG-1 variasi
ke_setup(); ketuk(app.t_mode["bot"].rect.center); ketuk(app.t_jumlah[3].rect.center); isi(0, "bot 2"); ketuk(app.t_mulai_main.rect.center)
k = app.kolom_nama
cek("BUG-1 VS BOT 3 pemain, P1='bot 2': error di P1, bukan di bot", app.layar_aktif == "setup" and k[0].error and not k[2].error, f"{[x.error for x in k[:3]]}")
ketuk(app.t_mode["pass"].rect.center); ketuk(app.t_jumlah[4].rect.center)
isi(0, "Ali"); isi(1, "Budi"); isi(2, "ali"); isi(3, "ALI"); ketuk(app.t_mulai_main.rect.center)
cek("BUG-1 Pass&Play: nama kembar ditandai di kolom ke-2 dan ke-3, P1 bersih", [bool(x.error) for x in k] == [False, False, True, True], f"{[x.error for x in k]}")

# --- BUG-3
isi(0, "A" * 50); cek("BUG-3 tempel 50 huruf -> 20", len(k[0].teks) == 20, str(len(k[0].teks)))
isi(0, "Ad\ni\tX\x00Y"); cek("BUG-3 tempel berisi Enter/Tab/NUL dibersihkan", k[0].teks == "AdiXY", repr(k[0].teks))

# --- BUG-4
for teks, harap, ket in [("😀", "", "emoji di luar BMP"), ("👍🏽", "", "emoji + warna kulit"), ("Andi❤️", "Andi", "hati ❤️ (U+2764+FE0F, di BMP)"),
                         ("☺✌⭐", "", "simbol BMP ☺ ✌ ⭐"), ("Сергей", "", "huruf Kiril"), ("李华", "", "huruf Han"),
                         ("Andi​", "Andi", "spasi tak terlihat U+200B"), ("José", "José", "huruf beraksen"), ("José", "José", "aksen gabung")]:
    isi(0, teks)
    cek(f"BUG-4 {ket}: {teks!r} -> {harap!r}", k[0].teks == harap, f"hasil {k[0].teks!r}")
isi(0, "😀"); isi(1, "Budi"); isi(2, "Cici"); isi(3, "Dodi"); ketuk(app.t_mulai_main.rect.center)
cek("BUG-4 nama hanya emoji -> kosong -> ditolak 'tidak boleh kosong'", k[0].error == "Nama tidak boleh kosong", k[0].error)

# --- mulai game 2 pemain dan uji layar game
font = app.huruf.teks_tebal
isi(0, "Andi"); ketuk(app.t_jumlah[2].rect.center); ketuk(app.t_mulai_main.rect.center); app.render()
gm = app.gm
cek("masuk ke game", app.layar_aktif == "main", app.pesan_error)

# --- AND-2: area sentuh SUARA yang diperbesar vs kartu pemain 2
s0 = app.suara.aktif
kartu2 = pygame.Rect(M.R_SKOR.x + 12 + (M.R_SKOR.w - 32) // 2 + 8, M.R_SKOR.y + 34, (M.R_SKOR.w - 32) // 2, 48)
ketuk((app.t_suara.centerx, kartu2.y + 3))
cek("AND-2 ketukan di tepi atas kartu pemain 2 TIDAK mengubah suara", app.suara.aktif == s0,
    f"area SUARA diperbesar {app.t_suara.inflate(24, 20)} menindih kartu pemain 2 {kartu2}")
app.suara.aktif = s0
# --- jawaban saat kartu soal masih meluncur masuk (geser hingga 40 px)
app.update(0.001); app.render()
geser = int((1 - M.ease_out(app.t_geser_soal)) * 40)
b = app.t_jawab["B"]
ketuk((b.right + geser - 3, b.centery))
cek(f"ketuk sisi kanan tombol B saat kartu baru meluncur (geser {geser}px) memilih B", gm.jawaban_terakhir == "B", f"tercatat {gm.jawaban_terakhir}")
# --- AND-4 latar belakang saat animasi bidak
while gm.state != MENUNGGU_DADU:
    if gm.state == MENJAWAB: app._App__jawab(gm.soal_aktif.kunci)
    app.update(0.1)
app._App__coba_kocok(); app.update(0.2)
anim_t = app.anim["t"]
app.handle_event(pygame.event.Event(APP_BG)); [app.update(0.05) for _ in range(40)]
cek("AND-4 animasi bidak berhenti saat aplikasi di latar", app.anim is not None and app.anim["t"] == anim_t, f"pygame {pygame.version.ver}: di_latar={app.di_latar}")
app.handle_event(pygame.event.Event(APP_FG)); app.di_latar = False
for _ in range(400):
    app.update(0.05)
    if gm.state not in (BERGERAK,): break
app.render()
cek("AND-4 setelah dibuka lagi animasi selesai & giliran lanjut", gm.state != BERGERAK and app.anim is None)
# --- potong_teks tepi
from tampilan import potong_teks
cek("potong_teks teks kosong / lebar negatif tidak error", potong_teks("", font, 0) == "" and potong_teks("Andi", font, -5) == "…")
print(f"\n{sum(hasil)}/{len(hasil)} lulus, {len(hasil) - sum(hasil)} gagal")
