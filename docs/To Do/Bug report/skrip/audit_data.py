"""Audit soal.json: ID/pertanyaan duplikat, pilihan kembar, spasi & kurung, sebaran kunci,
kunci = pilihan terpanjang, karakter yang tidak ada di font, dan soal/jawaban yang terpotong di layar.
Jalankan:  python "docs/To Do/Bug report/skrip/audit_data.py"
"""
import os, sys, json, re
from collections import Counter, defaultdict
AKAR = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", ".."))
sys.path.insert(0, AKAR); os.chdir(AKAR)
os.environ["SDL_VIDEODRIVER"] = "dummy"
import pygame; pygame.init(); pygame.display.set_mode((10,10))
import kanvas as gfx; gfx.atur_skala(1.0)
from rumus import PenataRumus
import main as M
d = json.load(open("soal.json", encoding="utf-8"))
ids = Counter(s["id"] for s in d)
print("ID duplikat:", [i for i,c in ids.items() if c>1])
teks = Counter((s["tingkat"], s["pertanyaan"].strip().lower()) for s in d)
dup = [t for t,c in teks.items() if c>1]
print("Pertanyaan duplikat (tingkat sama):", len(dup)); [print("  ", t) for t in dup[:20]]
teks2 = defaultdict(list)
for s in d: teks2[s["pertanyaan"].strip().lower()].append((s["id"], s["tingkat"]))
lintas = {k:v for k,v in teks2.items() if len(v)>1 and len({t for _,t in v})>1}
print("Pertanyaan sama lintas tingkat:", len(lintas)); [print("  ", v, k[:90]) for k,v in list(lintas.items())[:15]]
for s in d:
    vals = [v.strip().lower() for v in s["pilihan"].values()]
    if len(set(vals)) < 4: print("PILIHAN KEMBAR id", s["id"], s["pilihan"])
    for k,v in s["pilihan"].items():
        if v != v.strip() or "  " in v: print("spasi aneh id", s["id"], k, repr(v))
    if s["pertanyaan"] != s["pertanyaan"].strip() or "  " in s["pertanyaan"]: print("spasi aneh soal id", s["id"], repr(s["pertanyaan"]))
    for f in [s["pertanyaan"], *s["pilihan"].values()]:
        if f.count("{") != f.count("}"): print("KURUNG KURAWAL TIDAK SEIMBANG id", s["id"], f)
        if f.count("(") != f.count(")"): print("kurung tidak seimbang id", s["id"], f)
    if not s.get("materi"): print("materi kosong id", s["id"])
# distribusi kunci
for t in ("Mudah","Sedang","Sulit"):
    for k in ("Matematika","Penjas Orkes","Sejarah Indonesia"):
        c = Counter(s["kunci"] for s in d if s["tingkat"]==t and s["kategori"]==k)
        print(t,k,sum(c.values()),dict(sorted(c.items())))
# jawaban terpanjang selalu benar? (petunjuk tak sengaja)
pj = sum(1 for s in d if max(s["pilihan"], key=lambda h: len(s["pilihan"][h])) == s["kunci"])
print(f"Kunci = pilihan terpanjang: {pj}/{len(d)} ({pj/len(d):.0%}, acak ~25%)")
for kat in ("Penjas Orkes","Sejarah Indonesia","Matematika"):
    sub=[s for s in d if s["kategori"]==kat]
    pj = sum(1 for s in sub if max(s["pilihan"], key=lambda h: len(s["pilihan"][h])) == s["kunci"])
    print(f"   {kat}: {pj}/{len(sub)}")
# karakter yang tidak ada di font
from pygame import freetype
font = pygame.font.Font(os.path.join("assets/fonts/AtkinsonHyperlegible-Bold.ttf"), 24)
chars = Counter(ch for s in d for f in [s["pertanyaan"], *s["pilihan"].values()] for ch in f)
miss = [ch for ch in chars if ch not in "∘√" and ord(ch)>127 and font.metrics(ch)[0] is None]
print("Karakter non-ASCII:", sorted(c for c in chars if ord(c)>127))
print("Karakter tak ada di font:", miss)
# muat di layar?
lebar_soal = M.R_SOAL.w - 36
p24 = PenataRumus("AtkinsonHyperlegible-Bold.ttf", 24); p20 = PenataRumus("AtkinsonHyperlegible-Bold.ttf", 20); pj18 = PenataRumus("AtkinsonHyperlegible-Bold.ttf", 18)
lebar_tombol = (M.R_SOAL.w - 28 - 10)//2 - 56
potong = 0; sesak = 0; jpotong = 0
for s in d:
    penata = p24
    if len(penata.bungkus(s["pertanyaan"], lebar_soal)) > 2 or penata.tinggi(s["pertanyaan"], lebar_soal) > M.TINGGI_SOAL:
        penata = p20
    b = penata.bungkus(s["pertanyaan"], lebar_soal)
    if len(b) > 3:
        potong += 1; print("SOAL TERPOTONG (>3 baris) id", s["id"], len(b), s["pertanyaan"][:80])
    # ruang tegak: soal mulai y+78, tombol jawaban mulai di:
    y_tombol = M.R_SOAL.bottom - 14 - 2*46 - 6
    tinggi = penata.tinggi(s["pertanyaan"], lebar_soal) if len(b)<=3 else sum(penata.tinggi_baris(x) for x in b[:3])
    if M.R_SOAL.y + 78 + tinggi > y_tombol:
        sesak += 1
        if sesak <= 10: print("SOAL MENIMPA TOMBOL id", s["id"], f"bawah={M.R_SOAL.y+78+tinggi:.0f} > {y_tombol}", s["pertanyaan"][:70])
    for h,v in s["pilihan"].items():
        bb = pj18.bungkus(v, lebar_tombol)
        if len(bb) > 2 or any(pj18.ukur(x)[0] > lebar_tombol for x in bb):
            jpotong += 1; print("JAWABAN TERPOTONG/MELEBAR id", s["id"], h, v)
        elif pj18.tinggi(v, lebar_tombol) > 46:
            jpotong += 1; print("JAWABAN TERLALU TINGGI id", s["id"], h, v, pj18.tinggi(v, lebar_tombol))
    for x in b:
        if penata.ukur(x)[0] > lebar_soal: print("BARIS SOAL MELEBAR id", s["id"], penata.ukur(x)[0], lebar_soal)
print("total soal terpotong:", potong, " soal menimpa tombol:", sesak, " jawaban bermasalah:", jpotong)
