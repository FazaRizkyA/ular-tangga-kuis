"""Verifikasi independen kunci jawaban 300 soal Matematika (sympy + Fraction).
Butuh:  pip install sympy
Jalankan:  python "docs/To Do/Bug report/skrip/cek_mtk.py"
"""
import json, os, re, statistics
from fractions import Fraction as F
import sympy as sp
x, M = sp.symbols("x M")
d = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "..", "soal.json"), encoding="utf-8"))

def ke_sympy(t):
    t = t.strip().rstrip(".")
    t = t.replace("−", "-")
    while "\\frac" in t:
        t = re.sub(r"\\frac\{([^{}]*)\}\{([^{}]*)\}", r"((\1)/(\2))", t)
    t = re.sub(r"\^\{([^{}]*)\}", r"**(\1)", t)
    t = re.sub(r"\^(\w+)", r"**\1", t)
    t = re.sub(r"(\d)\s*([xM(])", r"\1*\2", t)
    t = re.sub(r"\)\s*\(", ")*(", t)
    t = t.replace(",", ".")
    return sp.sympify(t, locals={"x": x, "M": M})

def angka(t):
    t = t.strip().replace("Rp", "").replace("%", "").strip()
    if re.fullmatch(r"-?\d{1,3}(\.\d{3})+(,\d+)?", t):
        t = t.replace(".", "")
    t = t.replace(",", ".")
    return F(t)

def fungsi(q):
    defs = {}
    for nama, ekspr in re.findall(r"\b([fgh])\(x\) = (.+?)(?=,? dan |, [fgh]\(x\)|\. |, maka|, nilai| adalah|$)", q):
        defs[nama] = ke_sympy(ekspr)
    return defs

def komposisi(rantai, defs):
    e = x
    for nama in reversed(rantai):
        inv = nama.endswith("^{-1}")
        f = defs[nama[0]]
        if inv:
            y = sp.symbols("y"); sol = sp.solve(sp.Eq(f.subs(x, y), x), y); f = sol[0]
        e = f.subs(x, e)
    return sp.simplify(e)

def invers(f):
    y = sp.symbols("y")
    return sp.simplify(sp.solve(sp.Eq(f.subs(x, y), x), y)[0])

def hitung(s):
    q = s["pertanyaan"]; m = s["materi"]
    if m in ("Fungsi komposisi", "Fungsi invers"):
        defs = fungsi(q)
        mm = re.search(r"\(f ∘ g\)\(x\) = (.+?)\. Rumus ([fg])\(x\)", q)
        if mm:
            fg = ke_sympy(mm.group(1)); y = sp.symbols("y")
            if mm.group(2) == "g":   # f(g(x)) = fg -> g = f^-1(fg)
                return ("ekspr", sp.simplify(invers(defs["f"]).subs(x, fg)))
            # f(g(x)) = fg -> f(x) = fg(g^-1(x))
            return ("ekspr", sp.simplify(fg.subs(x, invers(defs["g"]))))
        mm = re.search(r"g\((-?\d+)\) = (-?\d+) dan f\(x\) = (.+?)\. Nilai \(f ∘ g\)\((-?\d+)\)", q)
        if mm:
            assert mm.group(1) == mm.group(4)
            return ("nilai", ke_sympy(mm.group(3)).subs(x, int(mm.group(2))))
        mm = re.search(r"Jika f\((-?\d+)\) = (-?\d+), maka nilai f\^\{-1\}\((-?\d+)\)", q)
        if mm:
            assert mm.group(2) == mm.group(3); return ("nilai", sp.Integer(int(mm.group(1))))
        mm = re.search(r"\(([fgh](?:\^\{-1\})?(?: ∘ [fgh](?:\^\{-1\})?)+)\)(\^\{-1\})?\((x|-?\d+)\)", q)
        if mm:
            rantai = [r.strip() for r in mm.group(1).split("∘")]
            e = komposisi(rantai, defs)
            if mm.group(2): e = invers(e)
            if mm.group(3) == "x": return ("ekspr", e)
            return ("nilai", e.subs(x, int(mm.group(3))))
        mm = re.search(r"Nilai f\^\{-1\}\((-?\d+)\) \+ f\((-?\d+)\)", q)
        if mm:
            f = defs["f"]; return ("nilai", sp.simplify(invers(f).subs(x, int(mm.group(1))) + f.subs(x, int(mm.group(2)))))
        mm = re.search(r"f\^\{-1\}\((-?\d+)\)", q)
        if mm:
            return ("nilai", sp.simplify(invers(defs["f"]).subs(x, int(mm.group(1)))))
        if re.search(r"f\^\{-1\}\(x\)|Invers dari fungsi", q):
            return ("ekspr", invers(defs["f"]))
        return None
    if m == "Mean, median, modus":
        def daftar(t): return [F(v) for v in re.findall(r"-?\d+", t)]
        mm = re.search(r"Median dari data (.+?) adalah", q)
        if mm: return ("nilai", F(statistics.median(daftar(mm.group(1)))))
        mm = re.search(r"Modus dari data (.+?) adalah", q)
        if mm:
            from collections import Counter; c = Counter(daftar(mm.group(1))); top = c.most_common()
            assert len(top) == 1 or top[0][1] > top[1][1], "modus ganda"; return ("nilai", top[0][0])
        mm = re.search(r"(?:mean\) dari data|Rata-rata nilainya|: )(.+?)(?:\. Rata-rata nilainya| adalah)", q)
        if "Rata-rata (mean) dari data" in q or "Nilai ulangan" in q:
            dd = daftar(q.split(":")[-1] if "Nilai ulangan" in q else q.split("data")[1].split("adalah")[0])
            return ("nilai", sum(dd, F(0)) / len(dd))
        mm = re.search(r"dikali (\d+) lalu ditambah (\d+)", q)
        if mm:
            dd = daftar(q.split("Data")[1].split("masing")[0]); a, b = int(mm.group(1)), int(mm.group(2))
            return ("nilai", F(statistics.median([v * a + b for v in dd])))
        mm = re.findall(r"(\d+) \((\d+) (?:anak|siswa)\)", q)
        if mm:
            pas = [(F(a), int(b)) for a, b in mm]
            if "Median" in q:
                dd = sorted(v for v, n in pas for _ in range(n)); return ("nilai", F(statistics.median(dd)))
            if "Modus" in q:
                top = sorted(pas, key=lambda p: -p[1]); assert top[0][1] > top[1][1]; return ("nilai", top[0][0])
            return ("nilai", sum(v * n for v, n in pas) / sum(n for _, n in pas))
        mm = re.search(r"Data (\d+) nilai: (.+?), dan x\. Jika rata-ratanya (\d+)", q)
        if mm:
            n = int(mm.group(1)); dd = daftar(mm.group(2)); return ("nilai", F(int(mm.group(3)) * n) - sum(dd))
        mm = re.search(r"Rata-rata (\d+) bilangan adalah (\d+)\. Jika (\d+) bilangan di antaranya (.+?), bilangan", q)
        if mm:
            return ("nilai", F(int(mm.group(1)) * int(mm.group(2))) - sum(daftar(mm.group(4))))
        mm = re.search(r"Rata-rata (\d+) siswa adalah (\d+)\. Rata-rata (\d+) siswa putra adalah (\d+)", q)
        if mm:
            n, r, n1, r1 = map(int, mm.groups()); return ("nilai", F(n * r - n1 * r1, n - n1))
        mm = re.search(r"nilai (\d+) siswa kelas A adalah (\d+), dan (\d+) siswa kelas B adalah (\d+)", q)
        if mm:
            a, ra, b, rb = map(int, mm.groups()); return ("nilai", F(a * ra + b * rb, a + b))
        return None
    if m == "Bunga tunggal & majemuk":
        rp = [angka(v) for v in re.findall(r"Rp([\d.]+\d)", q)]
        pr = [F(v.replace(",", ".")) / 100 for v in re.findall(r"([\d,]+)%", q)]
        th = re.search(r"(\d+) tahun", q); th = int(th.group(1)) if th else None
        if "dan" in q.split("menabung")[0] and "Selisih bunga" in q:
            return ("nilai", abs(rp[0] * (pr[0] - pr[1]) * th))
        if "Rumus modal akhirnya" in q:
            return ("rumus", None)
        if "bulan" in q:
            b = int(re.search(r"(\d+) bulan", q).group(1)); return ("nilai", rp[0] * pr[0] * b / 12)
        if "tiap semester" in q:
            return ("nilai", rp[0] * (1 + pr[0] / 2) ** (2 * th))
        if "Selisih hasil bunga majemuk dan bunga tunggal" in q:
            return ("nilai", rp[0] * (1 + pr[0]) ** th - rp[0] - rp[0] * pr[0] * th)
        if "bunganya saja" in q:
            return ("nilai", rp[0] * (1 + pr[0]) ** th - rp[0])
        if "majemuk" in q and "Besar modal" in q:
            return ("nilai", rp[0] * (1 + pr[0]) ** th)
        if "Lama menabung" in q:
            return ("nilai", rp[1] / (rp[0] * pr[0]))
        if "Persentase bunga" in q:
            bunga = rp[1] - rp[0] if "menjadi" in q else rp[1]
            return ("nilai", bunga / rp[0] / th * 100)
        if "Modal awalnya" in q:
            return ("nilai", rp[0] / (1 + pr[0] * th))
        if "Jumlah tabungan" in q:
            return ("nilai", rp[0] * (1 + pr[0] * th))
        if "Besar bunga" in q:
            return ("nilai", rp[0] * pr[0] * th)
    return None

def cocok(jenis, nilai, teks):
    try:
        if jenis == "ekspr":
            return sp.simplify(ke_sympy(teks.split("= ")[-1]) - nilai) == 0
        v = angka(teks.split()[0]) if " " in teks.strip() else angka(teks)
        if "bulan" in teks: v = v / 12
        nilai = F(str(sp.nsimplify(nilai))) if not isinstance(nilai, F) else nilai
        return abs(v - nilai) <= F(1, 100) * max(1, abs(nilai)) * F(1, 100)  or abs(v - nilai) < F(1, 2) and abs(nilai) > 1000 or abs(v-nilai) <= F(5,1000)
    except Exception as e:
        return None

ok = salah = lewat = 0
for s in d:
    if s["kategori"] != "Matematika": continue
    try:
        h = hitung(s)
    except Exception as e:
        print("GAGAL HITUNG", s["id"], e, s["pertanyaan"]); lewat += 1; continue
    if h is None or h[0] == "rumus":
        lewat += 1
        if h is None: print("TIDAK DITANGANI", s["id"], s["pertanyaan"][:90])
        continue
    jenis, nilai = h
    hasil = {k: cocok(jenis, nilai, v) for k, v in s["pilihan"].items()}
    benar = [k for k, v in hasil.items() if v]
    if benar == [s["kunci"]]:
        ok += 1
    else:
        salah += 1
        print(f"MASALAH id {s['id']} [{s['tingkat']}] kunci={s['kunci']} cocok={benar} hitung={nilai}\n   {s['pertanyaan']}\n   {s['pilihan']}")
print(f"Diverifikasi benar: {ok}, bermasalah: {salah}, dilewati: {lewat}")
