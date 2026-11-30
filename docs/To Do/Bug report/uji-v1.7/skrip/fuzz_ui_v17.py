"""Fuzz UI: event acak ke App (klik/sentuh, tombol, teks, gulir, QUIT, back)
python "docs/To Do/Bug report/uji-v1.5/skrip/fuzz_ui_v15.py" [pc|LxT] [seed] [frames]
Contoh Android:  ... fuzz_ui.py 2400x1080 3 20000
"""
import os, sys, random, traceback
AKAR = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "..", "..")); sys.path.insert(0, AKAR); os.chdir(AKAR)
os.environ["SDL_VIDEODRIVER"] = "dummy"; os.environ["SDL_AUDIODRIVER"] = "dummy"
ANDROID = sys.argv[1] if len(sys.argv) > 1 and sys.argv[1] != "pc" else None
if ANDROID:
    os.environ["ANDROID_ARGUMENT"] = "1"
import pygame
if ANDROID:
    LW, LH = map(int, ANDROID.split("x"))
    asli = pygame.display.set_mode
    pygame.display.set_mode = lambda size=(0, 0), flags=0, *a, **k: asli((LW, LH) if tuple(size) == (0, 0) else size)
seed = int(sys.argv[2]) if len(sys.argv) > 2 else 1
FRAMES = int(sys.argv[3]) if len(sys.argv) > 3 else 30000
random.seed(seed)
import main as M
from game import MENJAWAB, MENUNGGU_DADU
app = M.App()
print("IS_ANDROID", M.IS_ANDROID, "window", app.window.get_size() if app.window else None, "skala", round(app.skala, 3), "geser", app.geser)
masalah = []
def fisik(p):  # logis -> piksel jendela (seperti jari menyentuh layar)
    return (int(p[0] * app.skala + app.geser[0]), int(p[1] * app.skala + app.geser[1]))

def target_tombol():
    t = []
    for nama in dir(app):
        v = getattr(app, nama, None)
        if hasattr(v, "rect") and hasattr(v, "kena"): t.append(v.rect)
        if isinstance(v, dict):
            for w in v.values():
                if hasattr(w, "rect"): t.append(w.rect)
                elif isinstance(w, pygame.Rect): t.append(w)
        if isinstance(v, pygame.Rect): t.append(v)
    t += [k.rect for k in app.kolom_nama]
    return t

KEYS = [pygame.K_a, pygame.K_b, pygame.K_c, pygame.K_d, pygame.K_1, pygame.K_4, pygame.K_SPACE, pygame.K_RETURN,
        pygame.K_ESCAPE, pygame.K_AC_BACK, pygame.K_TAB, pygame.K_BACKSPACE, pygame.K_m, pygame.K_F11, pygame.K_x]
TEKS = ["a", "Budi", "  ", "😀", "ÄÖÜ", "x" * 30, "名前", "\t", "Bot 1", "pemain 2", "❤️", "👍🏽", "e\u0301", "\u200b", "\x00", "A\nB", "مرحبا", "bot 3"]
APP_BG, APP_FG = getattr(pygame, "APP_WILLENTERBACKGROUND", 0x103), getattr(pygame, "APP_DIDENTERFOREGROUND", 0x106)
latar = 0; lepas = 0
layar_dilihat = set(); menang = 0; frame = 0
dt = 1 / 30
for frame in range(FRAMES):
    layar_dilihat.add(app.layar_aktif)
    evs = []
    r = random.random()
    if r < 0.25:
        if random.random() < 0.8:
            rect = random.choice(target_tombol()); p = (rect.centerx + random.randint(-3, 3), rect.centery + random.randint(-3, 3))
        else:
            p = (random.uniform(-50, 1330), random.uniform(-50, 770))
        pos = fisik(p)
        evs += [pygame.event.Event(pygame.MOUSEBUTTONDOWN, pos=pos, button=random.choice([1, 1, 1, 3, 4])),
                pygame.event.Event(pygame.MOUSEBUTTONUP, pos=pos, button=1)]
        if ANDROID:
            evs.append(pygame.event.Event(pygame.FINGERDOWN, x=random.random(), y=random.random(), touch_id=0, finger_id=0, pressure=1))
    elif r < 0.33:
        k = random.choice(KEYS); evs.append(pygame.event.Event(pygame.KEYDOWN, key=k, mod=random.choice([0, 0, pygame.KMOD_ALT]), unicode="", scancode=0))
    elif r < 0.37:
        evs.append(pygame.event.Event(pygame.TEXTINPUT, text=random.choice(TEKS)))
    elif r < 0.39:
        evs.append(pygame.event.Event(pygame.MOUSEWHEEL, x=0, y=random.choice([-3, -1, 1, 5]), flipped=False))
    elif r < 0.392:
        evs.append(pygame.event.Event(pygame.QUIT))
    elif r < 0.397:
        # Android: aplikasi diminimalkan lalu dibuka lagi; kadang SDL membuat permukaan layar baru
        evs.append(pygame.event.Event(APP_BG)); latar += 1
        if ANDROID and random.random() < 0.5:
            pygame.display.set_mode((0, 0), pygame.FULLSCREEN)
        evs.append(pygame.event.Event(APP_FG))
    elif r < 0.399:
        evs.append(pygame.event.Event(APP_BG)); latar += 1   # di latar tanpa langsung kembali
    elif r < 0.401:
        evs.append(pygame.event.Event(APP_FG))
    try:
        for e in evs:
            app.handle_event(e)
        if not app.berjalan:
            app.berjalan = True  # anggap aplikasi dibuka lagi
        app.update(dt)
        if ANDROID and app.canvas.p is not pygame.display.get_surface() and app.canvas.p.get_parent() is not pygame.display.get_surface():  # v1.7: mode SCALED -> kanvas = layar itu sendiri
            if not lepas: masalah.append(f"frame {frame}: kanvas tidak lagi menempel ke permukaan layar aktif setelah aplikasi dibuka lagi")
            lepas += 1
        if frame % 3 == 0:
            app.render()
            getattr(app, "_App__tampilkan")()
        if app.layar_aktif == "pemenang" and app.gm and app.gm.pemenang:
            menang += 1 if "pemenang_dihitung" not in app.__dict__ else 0
            app.__dict__["pemenang_dihitung"] = True
        elif app.layar_aktif != "pemenang":
            app.__dict__.pop("pemenang_dihitung", None)
        if app.pesan_error and "kesalahan" in app.pesan_error.lower():
            masalah.append(app.pesan_error); app.pesan_error = ""
    except Exception as e:
        tb = traceback.format_exc()
        masalah.append(tb)
        if len(masalah) > 5: break
        app.layar_aktif = "menu"; app.gm = None; app.konfirmasi = False
print(f"latar_belakang={latar} di_latar_akhir={app.di_latar} frame_kanvas_lepas={lepas}")
print(f"frames={frame+1} layar={sorted(layar_dilihat)} permainan_selesai={menang}")
print("CRASH/ERROR:" if masalah else "Tanpa crash.")
for m in masalah[:5]: print(m)
