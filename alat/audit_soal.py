"""Audit isi soal.json (v1.7): mencari masalah penulisan dan pola yang bisa ditebak.

Yang diperiksa:
- id unik, teks soal tidak kembar, soal yang SANGAT mirip (bisa tampil ganda di tingkat berbeda)
- 4 pilihan berbeda (juga setelah huruf kecil/spasi dirapikan), tidak ada pilihan kosong
- spasi ganda, spasi di awal/akhir, tanda baca ganda, "..." di akhir soal isian
- kurung { } ( ) seimbang
- sebaran kunci A-D per mapel per tingkat
- bias: kunci = satu-satunya pilihan terpanjang (siswa bisa menebak dari panjang teks)

Jalankan dari folder source_code:  python alat/audit_soal.py
"""
import difflib
import json
import os
import re
import sys
from collections import Counter, defaultdict

AKAR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.chdir(AKAR)
data = json.load(open("soal.json", encoding="utf-8"))
masalah = defaultdict(list)


def catat(jenis, s, info=""):
    masalah[jenis].append(f"#{s['id']} ({s['kategori']}/{s['tingkat']}) {info}".strip())


ids = Counter(s["id"] for s in data)
for s in data:
    if ids[s["id"]] > 1:
        catat("id kembar", s)
    t = s["pertanyaan"]
    if "  " in t or t != t.strip():
        catat("spasi ganda / spasi di tepi", s, repr(t[:60]))
    if re.search(r"[,.;:!?]{2,}", t.replace("...", "")):
        catat("tanda baca ganda", s, t[:60])
    if t.count("{") != t.count("}") or t.count("(") != t.count(")"):
        catat("kurung tidak seimbang", s, t[:60])
    pil = s["pilihan"]
    norm = [re.sub(r"\s+", " ", v.strip().lower()) for v in pil.values()]
    if len(set(norm)) < 4:
        catat("pilihan kembar", s, str(list(pil.values())))
    for h, v in pil.items():
        if not v.strip():
            catat("pilihan kosong", s, h)
        if "  " in v or v != v.strip():
            catat("spasi ganda di pilihan", s, f"{h}: {v!r}")
        if v.count("{") != v.count("}") or v.count("(") != v.count(")"):
            catat("kurung tidak seimbang di pilihan", s, f"{h}: {v}")
    if s["kunci"] not in pil:
        catat("kunci tidak ada di pilihan", s)

teks = Counter(s["pertanyaan"] for s in data)
for s in data:
    if teks[s["pertanyaan"]] > 1:
        catat("teks soal kembar", s, s["pertanyaan"][:60])

# soal mirip (bukan Matematika, karena soal hitungan memang berpola sama)
non_mtk = [s for s in data if s["kategori"] != "Matematika"]
for i, a in enumerate(non_mtk):
    for b in non_mtk[i + 1:]:
        if a["kategori"] != b["kategori"]:
            continue
        r = difflib.SequenceMatcher(None, a["pertanyaan"].lower(), b["pertanyaan"].lower()).ratio()
        if r > 0.86:
            masalah["soal sangat mirip"].append(
                f"#{a['id']} & #{b['id']} ({a['tingkat']}/{b['tingkat']}, {r:.2f}): {a['pertanyaan'][:55]} | {b['pertanyaan'][:55]}")

sebaran = defaultdict(Counter)
bias = Counter()
total = Counter()
for s in data:
    k = (s["kategori"], s["tingkat"])
    sebaran[k][s["kunci"]] += 1
    total[k] += 1
    pj = {h: len(v) for h, v in s["pilihan"].items()}
    mx = max(pj.values())
    if pj[s["kunci"]] == mx and list(pj.values()).count(mx) == 1:
        bias[k] += 1

print(f"Audit {len(data)} soal\n")
if not masalah:
    print("Tidak ada masalah penulisan.")
for jenis, isi in masalah.items():
    print(f"[{jenis}] {len(isi)}")
    for baris in isi[:40]:
        print("   ", baris)
print("\nSebaran kunci & bias pilihan terpanjang:")
for k in sorted(total):
    print(f"  {k[0]:<18} {k[1]:<6} kunci {dict(sorted(sebaran[k].items()))}  "
          f"kunci = satu-satunya terpanjang: {bias[k]}/{total[k]}")
sys.exit(1 if any(j not in ("soal sangat mirip",) for j in masalah) else 0)
