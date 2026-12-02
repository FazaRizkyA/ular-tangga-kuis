"""Pemain sungguhan lewat sentuhan/klik piksel fisik. python "docs/To Do/Bug report/uji-v1.5/skrip/main_sentuh_v15.py" [pc|LxT] [ronde]
Pemain menjawab dan mengocok dadu lewat KETUKAN di piksel layar sampai menang,
lalu Main Lagi / Menu Utama / Back + Batal / YA, KELUAR."""
import os, sys, random, traceback
AKAR = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "..", "..")); sys.path.insert(0, AKAR); os.chdir(AKAR)
os.environ["SDL_VIDEODRIVER"] = "dummy"; os.environ["SDL_AUDIODRIVER"] = "dummy"
ANDROID = sys.argv[1] if sys.argv[1] != "pc" else None
if ANDROID: os.environ["ANDROID_ARGUMENT"] = "1"
import pygame
if ANDROID:
    LW, LH = map(int, ANDROID.split("x")); asli = pygame.display.set_mode
    pygame.display.set_mode = lambda size=(0, 0), flags=0, *a, **k: asli((LW, LH) if tuple(size) == (0, 0) else size)
RONDE = int(sys.argv[2]) if len(sys.argv) > 2 else 12
random.seed(5)
import main as M
from game import MENJAWAB, MENUNGGU_DADU, HASIL_JAWABAN, SELESAI
app = M.App(); masalah = []
def ketuk(p):
    pos = (int(p[0] * app.skala + app.geser[0]), int(p[1] * app.skala + app.geser[1]))
    app.handle_event(pygame.event.Event(pygame.MOUSEBUTTONDOWN, pos=pos, button=1))
    app.handle_event(pygame.event.Event(pygame.MOUSEBUTTONUP, pos=pos, button=1))
def tombol(k): app.handle_event(pygame.event.Event(pygame.KEYDOWN, key=k, mod=0, unicode="", scancode=0))
_f=[0]
def frame(n=1, paksa=True):
    for _ in range(n):
        app.update(1 / 30); _f[0]+=1
        if paksa or _f[0] % 15 == 0: app.render(); app._App__tampilkan()
try:
    frame(); ketuk(app.t_mulai.rect.center); frame()
    assert app.layar_aktif == "setup", "ketuk MULAI gagal: " + app.layar_aktif
    for r in range(RONDE):
        mode = "bot" if r % 2 else "pass"
        ketuk(app.t_mode[mode].rect.center); frame()
        ketuk(app.t_jumlah[2 + r % 3].rect.center)
        ketuk(app.t_kesulitan[["Mudah", "Sedang", "Sulit"][r % 3]].rect.center)
        ketuk(app.t_kategori[["Matematika", "Penjas Orkes", "Campuran"][(r // 3) % 3]].rect.center)
        # ganti nama pemain 1 lewat ketik
        ketuk(app.kolom_nama[0].rect.center)
        for _ in range(12): tombol(pygame.K_BACKSPACE)
        app.handle_event(pygame.event.Event(pygame.TEXTINPUT, text=f"Andi{r}"))
        frame(); ketuk(app.t_mulai_main.rect.center); frame()
        if app.layar_aktif != "main":
            masalah.append(f"ronde {r}: tidak masuk game, error={[k.error for k in app.kolom_nama]} {app.pesan_error}"); ketuk(app.t_kembali_setup.rect.center); ketuk(app.t_mulai.rect.center); continue
        f = 0
        while app.layar_aktif == "main" and f < 120000:
            gm = app.gm; p = gm.pemain_aktif
            if not p.is_bot() and random.random() < 0.1:
                if gm.state == MENJAWAB:
                    h = gm.soal_aktif.kunci if random.random() < 0.6 else random.choice("ABCD")
                    ketuk(app.t_jawab[h].center)
                    if gm.jawaban_terakhir != h: masalah.append(f"ketuk jawaban {h} tercatat {gm.jawaban_terakhir} (skala {app.skala})")
                elif gm.state in (MENUNGGU_DADU, HASIL_JAWABAN) and gm.benar_terakhir and app.anim is None and not gm.soal_ular:  # v1.8: soal ular benar tidak membuka dadu
                    app.render(); ketuk(app.t_kocok.rect.center)
                    if app.anim is None and gm.state != SELESAI: masalah.append("ketuk KOCOK tidak bereaksi")
            if random.random() < 0.002:  # tombol back lalu batal
                tombol(pygame.K_AC_BACK); frame()
                if not app.konfirmasi: masalah.append("Back tidak memunculkan konfirmasi")
                ketuk(app.t_batal.rect.center)
                if app.konfirmasi: masalah.append("BATAL tidak menutup konfirmasi")
            frame(paksa=False); f += 1
        if app.layar_aktif != "pemenang":
            masalah.append(f"ronde {r} tidak selesai ({app.layar_aktif})"); continue
        frame(); print(f"ronde {r}: {mode} {app.kesulitan} {app.jumlah} pemain {app.kategori} -> {app.gm.pemenang.nama} menang, {f} frame")
        if r % 4 == 3:
            ketuk(app.t_main_lagi.rect.center); frame()
            if app.layar_aktif != "main" or any(p.posisi != 1 for p in app.gm.pemain): masalah.append("Main Lagi gagal")
            tombol(pygame.K_AC_BACK); frame(); ketuk(app.t_ya_keluar.rect.center); frame()
            if app.layar_aktif != "menu": masalah.append("YA, KELUAR tidak ke menu")
        else:
            ketuk(app.t_menu.rect.center); frame()
            if app.layar_aktif != "menu": masalah.append("MENU UTAMA gagal")
        ketuk(app.t_mulai.rect.center); frame()
except Exception:
    masalah.append(traceback.format_exc())
print("MASALAH:" if masalah else "SEMUA RONDE OK", *masalah[:10], sep="\n")
