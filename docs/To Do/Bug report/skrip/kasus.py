"""Kasus tepi terarah di layar Setup & Game (nama 'Bot 1', tempel teks panjang, emoji,
Back di menu, waktu saat dialog konfirmasi, dll).
Jalankan:  python "docs/To Do/Bug report/skrip/kasus.py"            (PC)
           python "docs/To Do/Bug report/skrip/kasus.py" android    (emulasi Android)
"""
import os, sys
AKAR = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "..")); sys.path.insert(0, AKAR); os.chdir(AKAR)
os.environ["SDL_VIDEODRIVER"] = "dummy"; os.environ["SDL_AUDIODRIVER"] = "dummy"
if len(sys.argv) > 1: os.environ["ANDROID_ARGUMENT"] = "1"
import pygame
import main as M
from game import *
app = M.App()
def K(k): app.handle_event(pygame.event.Event(pygame.KEYDOWN, key=k, mod=0, unicode="", scancode=0))
def T(t): app.handle_event(pygame.event.Event(pygame.TEXTINPUT, text=t))
def klik(r): 
    p = r.center; pos = (int(p[0]*app.skala+app.geser[0]), int(p[1]*app.skala+app.geser[1]))
    app.handle_event(pygame.event.Event(pygame.MOUSEBUTTONDOWN, pos=pos, button=1))
app.render()
# 1. Back di menu utama (Android)
K(pygame.K_AC_BACK); print("1. Back di menu ->", app.layar_aktif, "konfirmasi", app.konfirmasi, "berjalan", app.berjalan)
# 2. Nama pemain 1 = 'Bot 1' di mode vs bot
klik(app.t_mulai.rect); app.render()
klik(app.t_mode["bot"].rect); klik(app.kolom_nama[0].rect)
for _ in range(15): K(pygame.K_BACKSPACE)
T("Bot 1"); klik(app.t_mulai_main.rect)
print("2. P1='Bot 1' vs bot ->", app.layar_aktif, [(k.teks, k.error, k.bisa_diubah) for k in app.kolom_nama[:2]])
# 3. tempel teks panjang
klik(app.kolom_nama[0].rect)
for _ in range(15): K(pygame.K_BACKSPACE)
T("A" * 50); print("3. tempel 50 huruf -> panjang", len(app.kolom_nama[0].teks), "(MAKS_KETIK", app.kolom_nama[0].MAKS_KETIK, ")")
for _ in range(60): K(pygame.K_BACKSPACE)
T("Andi")
# 4. ganti jumlah pemain saat kolom 4 fokus, lalu ketik
klik(app.t_mode["pass"].rect); klik(app.t_jumlah[4].rect); klik(app.kolom_nama[3].rect); klik(app.t_jumlah[2].rect)
T("zz"); print("4. kolom tersembunyi:", app.kolom_nama[3].teks, "fokus", [k.fokus for k in app.kolom_nama])
# 5. nama dengan emoji
klik(app.kolom_nama[1].rect)
for _ in range(15): K(pygame.K_BACKSPACE)
T("😀👍"); app.render(); klik(app.t_mulai_main.rect); print("5. nama emoji diterima? ->", app.layar_aktif, repr(app.kolom_nama[1].teks))
# 6. waktu berhenti saat dialog konfirmasi
app.render(); gm = app.gm; s0 = gm.sisa_waktu
K(pygame.K_AC_BACK); [app.update(0.05) for _ in range(200)]; print("6. waktu saat konfirmasi", s0, "->", gm.sisa_waktu)
K(pygame.K_ESCAPE)
# 7. ketuk jawaban saat konfirmasi terbuka
K(pygame.K_ESCAPE); klik(app.t_jawab["A"]); print("7. jawab saat dialog:", gm.jawaban_terakhir, gm.state); K(pygame.K_ESCAPE)
# 8. QUIT di layar main lalu QUIT lagi
app.handle_event(pygame.event.Event(pygame.QUIT)); print("8. QUIT pertama: konfirmasi", app.konfirmasi, "berjalan", app.berjalan)
app.konfirmasi = False
# 9. tekan Space / A saat giliran bot
app.render()
# 10. Mouse wheel log
for _ in range(5): app.handle_event(pygame.event.Event(pygame.MOUSEWHEEL, x=0, y=-1, flipped=False))
app.render(); print("10. gulir log", app.gulir_log)
# 11. timer habis tepat
gm.kurangi_waktu(1000); print("11. timeout ->", gm.state, gm.jawaban_terakhir)
# 12. text input rect di Android
print("12. skala", app.skala, "geser", app.geser, "rect kolom logis", app.kolom_nama[0].rect)
