"""Uji otomatis logika permainan (tanpa layar).

Menjalankan kasus uji dari PRD yang bisa diuji tanpa klik:
T2, T4-T12, T14, aturan kesulitan, soal tidak berulang, serta validasi
skor/posisi. Jalankan dari folder source_code:  python alat/uji_logika.py
"""
import json
import os
import random
import sys
import tempfile
from collections import Counter

AKAR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, AKAR)
os.chdir(AKAR)
os.environ.setdefault("SDL_VIDEODRIVER", "dummy")

import pygame  # noqa: E402

from config import KESULITAN, SKOR_BENAR, BONUS_TANGGA, JUMLAH_PETAK, KATEGORI, KATEGORI_ULAR  # noqa: E402
from pemain import Pemain, Bot  # noqa: E402
from soal import BankSoal  # noqa: E402
from dadu import Dadu  # noqa: E402
from papan import Papan  # noqa: E402
sys.path.insert(0, os.path.join(AKAR, "alat"))
from cek_tata_letak import masalah as masalah_tata_letak  # noqa: E402
from game import GameManager, MENJAWAB, HASIL_JAWABAN, MENUNGGU_DADU, BERGERAK, SELESAI  # noqa: E402

gagal = 0


def cek(nama, kondisi):
    global gagal
    print(("LULUS " if kondisi else "GAGAL ") + nama)
    if not kondisi:
        gagal += 1


class DaduTetap(Dadu):
    """Dadu palsu untuk pengujian: nilainya bisa diatur."""

    def __init__(self, nilai):
        super().__init__()
        self.atur = nilai

    def kocok(self):
        return self.atur


def buat_game(nilai_dadu=1, jumlah=2, kesulitan="Sedang", kategori="Campuran"):
    bank = BankSoal()
    ok, _ = bank.muat("soal.json")
    assert ok
    dadu = DaduTetap(nilai_dadu)
    gm = GameManager(Papan(kesulitan), bank, dadu, kategori)
    pemain = [Pemain(f"P{i}", (0, 0, 0), i + 1) for i in range(jumlah)]
    gm.mulai_permainan(pemain)
    return gm, dadu, bank


def jawab_benar(gm):
    gm.jawab(gm.soal_aktif.kunci)
    gm.lanjut_setelah_hasil()


def salah_dari(gm):
    return next(h for h in "ABCD" if h != gm.soal_aktif.kunci)


# ================================================================ bank soal
bank = BankSoal()
ok, pesan = bank.muat("soal.json")
cek(f"soal.json dimuat ({pesan}): 600 soal giliran + 300 soal ular",
    ok and pesan.startswith("900") and bank.jumlah() == 600 and bank.jumlah(KATEGORI_ULAR) == 300 and bank.jumlah_dilewati == 0)
data = json.load(open("soal.json", encoding="utf-8"))
for tingkat in KESULITAN:
    cek(f"{tingkat}: Campuran 200 soal (Matematika + Penjas, tanpa Sejarah)", bank.jumlah("Campuran", tingkat) == 200)
    for kat in [*KATEGORI, KATEGORI_ULAR]:
        isi = [s for s in data if s["kategori"] == kat and s["tingkat"] == tingkat]
        kunci = Counter(s["kunci"] for s in isi)
        cek(f"{tingkat} {kat}: 100 soal, kunci A-D seimbang {dict(kunci)}",
            len(isi) == 100 and set(kunci.values()) == {25} and bank.jumlah(kat, tingkat) == 100)
cek("id soal unik", len({s["id"] for s in data}) == len(data))
cek("teks soal tidak ada yang kembar", len({s["pertanyaan"] for s in data}) == len(data))
cek("4 pilihan tiap soal berbeda", all(len(set(s["pilihan"].values())) == 4 for s in data))
MATERI_MTK = {"Bunga tunggal & majemuk", "Fungsi komposisi", "Fungsi invers", "Mean, median, modus"}
for tingkat in KESULITAN:
    mtk_materi = Counter(s.get("materi") for s in data if s["kategori"] == "Matematika" and s["tingkat"] == tingkat)
    cek(f"{tingkat}: materi Matematika 4 x 25 {dict(mtk_materi)}",
        set(mtk_materi) == MATERI_MTK and set(mtk_materi.values()) == {25})
pj_materi = Counter(s.get("materi") for s in data if s["kategori"] == "Penjas Orkes")
cek(f"materi Penjas lengkap {dict(pj_materi)}", set(pj_materi) == {"Renang", "Sepak bola", "Bulu tangkis"})

# muat di layar: diukur dengan penata rumus yang sama dengan main.py
pygame.init()
from rumus import PenataRumus  # noqa: E402
rumus_soal = PenataRumus("AtkinsonHyperlegible-Bold.ttf", 24)
rumus_soal_kecil = PenataRumus("AtkinsonHyperlegible-Bold.ttf", 20)
rumus_jawab = PenataRumus("AtkinsonHyperlegible-Bold.ttf", 18)
lebar_soal = 560 - 36
lebar_jawab = (560 - 28 - 10) // 2 - 56
TINGGI_SOAL, TINGGI_JAWAB = 68, 46
terlalu_panjang = []
for s in data:
    penata = rumus_soal
    if len(penata.bungkus(s["pertanyaan"], lebar_soal)) > 2 or penata.tinggi(s["pertanyaan"], lebar_soal) > TINGGI_SOAL:
        penata = rumus_soal_kecil
    if len(penata.bungkus(s["pertanyaan"], lebar_soal)) > 3 or penata.tinggi(s["pertanyaan"], lebar_soal) > TINGGI_SOAL + 8:
        terlalu_panjang.append((s["id"], "soal"))
    for v in s["pilihan"].values():
        baris = rumus_jawab.bungkus(v, lebar_jawab)
        if len(baris) > 2 or rumus_jawab.tinggi(v, lebar_jawab) > TINGGI_JAWAB or any(rumus_jawab.ukur(b)[0] > lebar_jawab for b in baris):
            terlalu_panjang.append((s["id"], v))
cek(f"semua soal & jawaban (termasuk rumus) muat di kartu {terlalu_panjang[:5]}", not terlalu_panjang)
mtk = [s for s in data if s["kategori"] == "Matematika"]
teks_mtk = " ".join(s["pertanyaan"] + " " + " ".join(s["pilihan"].values()) for s in mtk)
cek("rumus Matematika memakai pecahan/pangkat tulis (tanpa '/' atau pangkat '^angka' polos)",
    "/" not in teks_mtk and "\\frac" in teks_mtk and "^{" in teks_mtk and not any(c in teks_mtk for c in "²³"))
urai = rumus_soal.urai("\\frac{1}{x^{6}} + √{48} + (f ∘ g)(x)")
cek("penata rumus mengenali pecahan, pangkat, akar, komposisi",
    [n[0] for n in urai if n[0] != "spasi"][:1] == ["pecahan"] and any(n[0] == "akar" for n in urai) and any(n[0] == "komposisi" for n in urai))

# ================================================================ dadu 3D hasil Blender
pygame.display.set_mode((1, 1))
from dadu3d import DaduRender  # noqa: E402
dadu_r = DaduRender()
cek("gambar dadu Blender (6 angka) termuat", dadu_r.siap)
dadu_rusak = DaduRender(os.path.join("assets", "folder_tidak_ada"))
cek("file dadu Blender hilang: tidak crash, memakai dadu buatan kode", not dadu_rusak.siap)

# ================================================================ T10, T11, soal rusak
ok, pesan = BankSoal().muat("tidak_ada.json")
cek(f"T10 file hilang -> '{pesan}'", not ok and pesan == "File soal tidak ditemukan")
tmp = os.path.join(tempfile.gettempdir(), "soal_rusak.json")
with open(tmp, "w", encoding="utf-8") as f:
    f.write("{ ini bukan json")
ok, pesan = BankSoal().muat(tmp)
cek(f"T11 file rusak -> '{pesan}'", not ok and pesan == "Format soal.json rusak")
with open(tmp, "w", encoding="utf-8") as f:
    json.dump([data[0], {"id": 999, "kategori": "X", "pertanyaan": "?", "pilihan": {"A": "1"}, "kunci": "E"}], f)
b = BankSoal()
ok, _ = b.muat(tmp)
cek("soal tidak valid dilewati, sisanya dipakai", ok and b.jumlah() == 1 and b.jumlah_dilewati == 1)

# ================================================================ T12: soal tidak berulang
b = BankSoal()
b.muat("soal.json")
dilihat = [b.ambil_acak("Matematika", "Sulit") for _ in range(100)]
cek("100 soal Matematika Sulit keluar tanpa berulang, semuanya tingkat Sulit",
    len({s.id for s in dilihat}) == 100 and all(s.kategori == "Matematika" and s.tingkat == "Sulit" for s in dilihat))
s101 = b.ambil_acak("Matematika", "Sulit")
cek("T12 soal ke-101 dipinjam dari mapel lain di tingkat yang sama",
    b.dipinjam and s101.kategori != "Matematika" and s101.tingkat == "Sulit")
semua = {s.id for s in dilihat} | {s101.id}
for _ in range(99):
    semua.add(b.ambil_acak("Matematika", "Sulit").id)
cek("200 soal giliran Sulit keluar semua tanpa berulang, tidak ada soal Sejarah",
    len(semua) == 200 and b.sisa(KATEGORI_ULAR, "Sulit") == 100)
cek("soal tingkat lain belum tersentuh", b.sisa("Campuran", "Mudah") == 200 and b.sisa("Campuran", "Sedang") == 200)
b.ambil_acak("Matematika", "Sulit")
cek("baru setelah 200 soal giliran Sulit habis, soal diacak ulang", b.baru_diacak and b.sisa("Campuran", "Mudah") == 200)

# v1.8: soal ular (Sejarah Indonesia) terpisah dari soal giliran
b = BankSoal()
b.muat("soal.json")
campuran = [b.ambil_acak("Campuran", "Sedang") for _ in range(200)]
cek("kategori Campuran tidak pernah memberi soal Sejarah", all(s.kategori in KATEGORI for s in campuran))
ular = [b.ambil_acak(KATEGORI_ULAR, "Sedang") for _ in range(100)]
cek("100 soal ular Sedang keluar tanpa berulang, semuanya Sejarah Indonesia Sedang",
    len({s.id for s in ular}) == 100 and all(s.kategori == KATEGORI_ULAR and s.tingkat == "Sedang" for s in ular))
s_ular = b.ambil_acak(KATEGORI_ULAR, "Sedang")
cek("soal ular habis: tidak meminjam mapel lain, soal Sejarah diacak ulang",
    s_ular.kategori == KATEGORI_ULAR and b.baru_diacak and not b.dipinjam)

for tingkat in KESULITAN:
    gm, _, _ = buat_game(kesulitan=tingkat)
    tk = set()
    for _ in range(10):
        tk.add(gm.soal_aktif.tingkat)
        gm.jawab(salah_dari(gm))
        gm.lanjut_setelah_hasil()
    cek(f"game {tingkat}: soal yang keluar bertingkat {tingkat}", tk == {tingkat})

gm, _, bank_g = buat_game(kategori="Penjas Orkes")
id_game1 = set()
for _ in range(30):
    id_game1.add(gm.soal_aktif.id)
    gm.jawab(salah_dari(gm))
    gm.lanjut_setelah_hasil()
gm.reset()
id_game2 = set()
for _ in range(30):
    id_game2.add(gm.soal_aktif.id)
    gm.jawab(salah_dari(gm))
    gm.lanjut_setelah_hasil()
cek("dalam satu game soal tidak berulang", len(id_game1) == 30)
cek("Main Lagi memakai soal yang berbeda dari game sebelumnya", not (id_game1 & id_game2) and len(id_game2) == 30)

# ================================================================ kesulitan
jumlah_ular = [len(KESULITAN[k]["ular"]) for k in ("Mudah", "Sedang", "Sulit")]
jumlah_tangga = [len(KESULITAN[k]["tangga"]) for k in ("Mudah", "Sedang", "Sulit")]
akurasi = [KESULITAN[k]["akurasi_bot"] for k in ("Mudah", "Sedang", "Sulit")]
cek(f"ular makin banyak: {jumlah_ular}", jumlah_ular[0] < jumlah_ular[1] < jumlah_ular[2])
cek(f"tangga makin sedikit: {jumlah_tangga}", jumlah_tangga[0] > jumlah_tangga[1] > jumlah_tangga[2])
cek(f"bot makin pintar: {akurasi}", akurasi[0] < akurasi[1] < akurasi[2])
for nama, aturan in KESULITAN.items():
    t, u = aturan["tangga"], aturan["ular"]
    awal = set(t) | set(u)
    ujung = set(t.values()) | set(u.values())
    sah = (all(a < b for a, b in t.items()) and all(a > b for a, b in u.items())
           and not (awal & ujung) and len(awal) == len(t) + len(u)
           and all(1 < n < JUMLAH_PETAK for n in awal | ujung))
    cek(f"{nama}: letak ular & tangga sah (tidak saling tumpuk)", sah)
    soal_letak = masalah_tata_letak(t, u)
    cek(f"{nama}: tangga tidak berdekatan/segaris {soal_letak or ''}", not soal_letak)

R = random.Random(1)
soal_uji = buat_game()[0].soal_aktif
for nama in ("Mudah", "Sulit"):
    random.seed(7)
    bot = Bot("B", (0, 0, 0), 2, KESULITAN[nama]["akurasi_bot"])
    benar = sum(bot.pilih_jawaban(soal_uji) == soal_uji.kunci for _ in range(4000)) / 4000
    KESULITAN[nama]["_uji"] = benar
cek(f"bot Sulit lebih sering benar ({KESULITAN['Sulit']['_uji']:.2f}) dari bot Mudah ({KESULITAN['Mudah']['_uji']:.2f})",
    KESULITAN["Sulit"]["_uji"] > KESULITAN["Mudah"]["_uji"] + 0.25)

# ================================================================ T5, T14, T4, waktu habis
gm, dadu, _ = buat_game()
p = gm.pemain_aktif
gm.jawab(gm.soal_aktif.kunci)
cek("T5 jawab benar +10 skor", p.skor == SKOR_BENAR and gm.state == HASIL_JAWABAN)
gm.lanjut_setelah_hasil()
cek("T5 tombol dadu terbuka (MENUNGGU_DADU)", gm.state == MENUNGGU_DADU)
dadu.atur = 1
n1, n2 = gm.kocok_dadu(), gm.kocok_dadu()
cek("T14 kocok kedua diabaikan", n1 == 1 and n2 is None and gm.state == BERGERAK)

gm, _, _ = buat_game()
p0 = gm.pemain_aktif
gm.jawab(salah_dari(gm))
cek("T4 jawab salah tanpa skor", p0.skor == 0 and gm.state == HASIL_JAWABAN)
gm.lanjut_setelah_hasil()
cek("T4 giliran pindah", gm.pemain_aktif is not p0 and gm.state == MENJAWAB and p0.posisi == 1)

gm, _, _ = buat_game()
gm.kurangi_waktu(31)
cek("waktu habis dianggap salah", gm.state == HASIL_JAWABAN and gm.jawaban_terakhir is None)

# ================================================================ T6: tangga & ular semua kesulitan
for nama, aturan in KESULITAN.items():
    semua_ok = True
    for bawah, atas in aturan["tangga"].items():
        gm, dadu, _ = buat_game(kesulitan=nama)
        p = gm.pemain_aktif
        p.pindah_ke(bawah - 1)
        jawab_benar(gm)
        dadu.atur = 1
        gm.kocok_dadu()
        semua_ok &= p.posisi == atas and p.skor == SKOR_BENAR + BONUS_TANGGA
    ular_ok = True
    for kepala, ekor in aturan["ular"].items():
        for benar in (False, True):
            gm, dadu, _ = buat_game(kesulitan=nama)
            p = gm.pemain_aktif
            p.pindah_ke(kepala - 1)
            jawab_benar(gm)
            dadu.atur = 1
            gm.kocok_dadu()
            ular_ok &= p.posisi == kepala and gm.state == BERGERAK  # belum turun
            gm.selesai_animasi()
            soal = gm.soal_aktif
            ular_ok &= (gm.state == MENJAWAB and gm.soal_ular and gm.pemain_aktif is p and gm.petak_ular == (kepala, ekor)
                        and soal.kategori == KATEGORI_ULAR and soal.tingkat == nama)
            ular_ok &= gm.kocok_dadu() is None  # dadu terkunci selama soal ular
            gm.jawab(soal.kunci if benar else salah_dari(gm))
            ular_ok &= p.posisi == kepala and gm.state == HASIL_JAWABAN
            gm.lanjut_setelah_hasil()
            if benar:
                ular_ok &= p.posisi == kepala and p.skor == 2 * SKOR_BENAR and "tetap di petak" in gm.log[0][1]
            else:
                ular_ok &= p.posisi == ekor and p.skor == SKOR_BENAR and "turun ular" in gm.log[0][1]
            ular_ok &= gm.pemain_aktif is not p and gm.state == MENJAWAB and not gm.soal_ular
    cek(f"T6 {nama}: semua tangga naik +{BONUS_TANGGA}", semua_ok)
    cek(f"T6 {nama}: di kepala ular muncul soal Sejarah {nama}; benar tetap (+{SKOR_BENAR}), salah turun ke ekor", ular_ok)

# ================================================================ T7 pantul, T8 finis, T9 main lagi
gm, dadu, _ = buat_game(kesulitan="Sedang")
p = gm.pemain_aktif
p.pindah_ke(60)
jawab_benar(gm)
dadu.atur = 5
gm.kocok_dadu()
jalur_t7 = gm.info_gerak["jalur"]
gm.selesai_animasi()
cek("T7 60 + 5 memantul (61-64-63), berhenti di kepala ular 63 lalu muncul soal ular",
    jalur_t7 == [61, 62, 63, 64, 63] and p.posisi == 63 and gm.soal_ular and gm.petak_ular == (63, 45))
gm.kurangi_waktu(31)
gm.lanjut_setelah_hasil()
cek("soal ular kehabisan waktu dianggap salah: turun 63 ke 45", p.posisi == 45 and "kehabisan waktu di soal ular" in gm.log[0][1])

gm, dadu, _ = buat_game()
p = gm.pemain_aktif
p.pindah_ke(61)
jawab_benar(gm)
dadu.atur = 3
gm.kocok_dadu()
gm.selesai_animasi()
cek(f"T8 mendarat tepat di {JUMLAH_PETAK} -> SELESAI", gm.state == SELESAI and gm.pemenang is p)
gm.reset()
cek("T9 Main Lagi: posisi 1, skor 0, pemain sama",
    all(x.posisi == 1 and x.skor == 0 and not x.sudah_menang for x in gm.pemain) and gm.state == MENJAWAB and len(gm.pemain) == 2)

# ================================================================ T2 giliran
gm, _, _ = buat_game(jumlah=4)
urutan = []
for _ in range(8):
    urutan.append(gm.pemain_aktif.nomor)
    gm.jawab(salah_dari(gm))
    gm.lanjut_setelah_hasil()
cek("T2 giliran 4 pemain berputar sesuai urutan", urutan == [1, 2, 3, 4, 1, 2, 3, 4])

# ================================================================ OOP
p = Pemain("X", (0, 0, 0), 1)
try:
    p.skor = -1
    cek("setter skor menolak negatif", False)
except ValueError:
    cek("setter skor menolak negatif", True)
try:
    p.pindah_ke(JUMLAH_PETAK + 1)
    cek(f"pindah_ke menolak petak {JUMLAH_PETAK + 1}", False)
except ValueError:
    cek(f"pindah_ke menolak petak {JUMLAH_PETAK + 1}", True)
gm, _, _ = buat_game()
cek("Bot akurasi 100% selalu benar", Bot("B", (0, 0, 0), 2, akurasi=1.0).pilih_jawaban(gm.soal_aktif) == gm.soal_aktif.kunci)
cek("Pemain manusia tidak memilih sendiri", Pemain("H", (0, 0, 0), 1).pilih_jawaban(gm.soal_aktif) is None)

# --- v1.9: cek versi terbaru di GitHub (tanpa internet: pengambil data diganti) ---
from pembaruan import CekPembaruan, urai_versi, lebih_baru  # noqa: E402

cek("Cek versi: 'v1.9', '1.9', '1.9.0' dibaca sama", urai_versi("v1.9") == urai_versi("1.9") == urai_versi("1.9.0") == (1, 9))
cek("Cek versi: teks aneh ('', 'beta', None) tidak dianggap versi",
    urai_versi("") is None and urai_versi("beta") is None and urai_versi(None) is None)
cek("Cek versi: 1.10 lebih baru dari 1.9 (bukan dibanding sebagai teks)", lebih_baru("v1.10", "1.9"))
cek("Cek versi: versi sama atau lebih lama tidak dianggap baru",
    not lebih_baru("v1.9", "1.9") and not lebih_baru("v1.8", "1.9") and not lebih_baru("v1.9.0", "1.9"))


def cek_dengan(jawaban, versi="1.9"):
    def ambil(_versi):
        if isinstance(jawaban, Exception):
            raise jawaban
        return jawaban
    c = CekPembaruan(versi, ambil=ambil)
    c.mulai()
    c.tunggu(5)
    return c


c = cek_dengan('{"tag_name": "v2.0"}')
cek("Cek versi: GitHub v2.0 > 1.9, pop-up perlu muncul", c.selesai and c.ada_pembaruan and c.versi_github == "2.0")
c = cek_dengan('{"tag_name": "v1.9"}')
cek("Cek versi: GitHub sama (v1.9), pop-up tidak muncul", c.selesai and not c.ada_pembaruan and c.versi_github == "1.9")
c = cek_dengan('{"tag_name": "v1.8"}')
cek("Cek versi: GitHub lebih lama (v1.8), pop-up tidak muncul", c.selesai and not c.ada_pembaruan)
c = cek_dengan(OSError("tidak ada internet"))
cek("Cek versi: tanpa internet tidak crash dan diam", c.selesai and not c.ada_pembaruan and "OSError" in c.pesan)
c = cek_dengan(TimeoutError("lambat"))
cek("Cek versi: GitHub lambat (timeout) tidak crash dan diam", c.selesai and not c.ada_pembaruan)
hasil = [cek_dengan(j) for j in ("bukan json", "[]", '{"message": "rate limit"}', '{"tag_name": "rilis-baru"}')]
cek("Cek versi: jawaban rusak / batas akses GitHub tidak crash dan diam", all(h.selesai and not h.ada_pembaruan for h in hasil))

print()
print("SEMUA LULUS" if gagal == 0 else f"{gagal} UJI GAGAL")
sys.exit(1 if gagal else 0)
