"""v1.8 (salinan dari skrip tim, disesuaikan aturan soal ular): kepala ular memberi soal Sejarah;
benar = tetap di kepala ular, salah/waktu habis = turun ke ekor, lalu giliran pindah.

Fuzz GameManager: method dipanggil dalam urutan ACAK (termasuk di state yang salah)
dan setiap langkah dibandingkan dengan wasit independen (posisi, skor, giliran, pemenang).
Jalankan:  python "docs/To Do/Bug report/skrip/fuzz_logika.py" [seed]
"""
import os, sys, random
AKAR = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "..", "..")); sys.path.insert(0, AKAR); os.chdir(AKAR)
os.environ["SDL_VIDEODRIVER"] = "dummy"
import pygame; pygame.init()
from config import KESULITAN, KATEGORI, KATEGORI_ULAR, JUMLAH_PETAK, SKOR_BENAR, BONUS_TANGGA
from game import *
from papan import Papan
from pemain import Pemain, Bot
from soal import BankSoal
from dadu import Dadu
random.seed(int(sys.argv[1]) if len(sys.argv) > 1 else 1)
masalah = []
def L(m):
    if len(masalah) < 40: masalah.append(m)

# --- konfigurasi papan
for k, a in KESULITAN.items():
    t, u = a["tangga"], a["ular"]
    if set(t) & set(u): L(f"{k}: petak tangga & ular bertumpuk {set(t)&set(u)}")
    for b, at in t.items():
        if not b < at: L(f"{k}: tangga {b}->{at} tidak naik")
        if at in u or at in t: L(f"{k}: ujung tangga {at} berupa petak efek (berantai, efek tidak dijalankan)")
    for kp, ek in u.items():
        if not ek < kp: L(f"{k}: ular {kp}->{ek} tidak turun")
        if ek in t or ek in u: L(f"{k}: ekor ular {ek} berupa petak efek")
    for p in [*t, *t.values(), *u, *u.values()]:
        if not 1 < p < JUMLAH_PETAK and p not in t.values(): L(f"{k}: petak {p} di luar 2..63")
    if JUMLAH_PETAK in t or JUMLAH_PETAK in u or 1 in t or 1 in u: L(f"{k}: petak 1/64 punya efek")

bank = BankSoal(); assert bank.muat("soal.json")[0]
STATE = {MENJAWAB, HASIL_JAWABAN, MENUNGGU_DADU, BERGERAK, GANTI_GILIRAN, SELESAI}
total = 0
for g in range(3000):
    kes = random.choice(list(KESULITAN)); kat = random.choice([*KATEGORI, "Campuran"])
    papan = Papan(kes); n = random.randint(2, 4)
    pem = [(Bot if random.random() < .4 else Pemain)(f"P{i}", (0,0,0), i+1) for i in range(n)]
    gm = GameManager(papan, bank, Dadu(), kat); gm.mulai_permainan(pem)
    exp_skor = {p.nomor: 0 for p in pem}; giliran = 0
    for langkah in range(400000):
        st = gm.state; aktif = gm.pemain_aktif; pos0 = aktif.posisi
        if st not in STATE: L(f"state aneh {st}")
        if gm.pemain_aktif is not pem[giliran]: L(f"giliran salah g{g}"); break
        aksi = random.choice(["jawab", "jawabsalah", "jawabaneh", "waktu", "lanjut", "kocok", "anim", "giliran?"])
        if aksi == "jawab":
            soal = gm.soal_aktif; r = gm.jawab(soal.kunci if soal else "A")
            if st == MENJAWAB:
                if r is not True: L("jawab benar tidak True")
                exp_skor[aktif.nomor] += SKOR_BENAR
                if soal.tingkat != kes: L(f"soal tingkat {soal.tingkat} di papan {kes}")
                if gm.soal_ular != (soal.kategori == KATEGORI_ULAR): L(f"soal {soal.kategori} salah tempat (soal_ular={gm.soal_ular})")
            elif r is not None: L(f"jawab diterima di state {st}")
        elif aksi in ("jawabsalah", "jawabaneh"):
            soal = gm.soal_aktif
            h = next(x for x in "ABCD" if x != soal.kunci) if aksi == "jawabsalah" else random.choice(["a", "E", "", 1, None])
            r = gm.jawab(h)
            if st == MENJAWAB and r: L(f"jawaban aneh {h!r} dinilai benar")
        elif aksi == "waktu":
            gm.kurangi_waktu(random.choice([0.01, 5, 31, -1]))
        elif aksi == "lanjut":
            sebelum_benar = gm.benar_terakhir; ular = gm.petak_ular
            gm.lanjut_setelah_hasil()
            if st == HASIL_JAWABAN and ular:
                giliran = (giliran + 1) % n
                harus = ular[0] if sebelum_benar else ular[1]
                if aktif.posisi != harus: L(f"soal ular {sebelum_benar}: posisi {aktif.posisi} != {harus}")
            elif st == HASIL_JAWABAN and not sebelum_benar: giliran = (giliran + 1) % n
        elif aksi == "kocok":
            r = gm.kocok_dadu()
            if st != MENUNGGU_DADU and r is not None: L(f"dadu terkocok di state {st}")
            if r is not None:
                info = gm.info_gerak; jalur = info["jalur"]
                if len(jalur) != r: L("panjang jalur != dadu")
                # wasit
                p, arah = pos0, 1
                for _ in range(r):
                    if p == JUMLAH_PETAK: arah = -1
                    p += arah
                if p in papan.tangga: p2 = papan.tangga[p]; exp_skor[aktif.nomor] += BONUS_TANGGA
                elif p in papan.ular: p2 = p  # v1.8: belum turun, menunggu soal ular
                else: p2 = p
                if aktif.posisi != p2: L(f"posisi {aktif.posisi} != wasit {p2} (dari {pos0}, dadu {r})")
                if aktif.sudah_menang != (p2 == JUMLAH_PETAK): L("status menang salah")
        elif aksi == "anim":
            gm.selesai_animasi()
            if st == BERGERAK and gm.state != SELESAI and not gm.soal_ular: giliran = (giliran + 1) % n
            if st == BERGERAK and gm.soal_ular and (gm.state != MENJAWAB or gm.soal_aktif.kategori != KATEGORI_ULAR): L("soal ular tidak muncul")
        if gm.state == HASIL_JAWABAN and st == MENJAWAB and aksi == "waktu" and gm.jawaban_terakhir is not None:
            L("waktu habis tetapi jawaban tercatat")
        for p in pem:
            if not 1 <= p.posisi <= 64: L("posisi di luar papan")
            if p.skor != exp_skor[p.nomor]: L(f"skor {p.nama} {p.skor} != {exp_skor[p.nomor]}"); exp_skor[p.nomor] = p.skor
        if gm.state == SELESAI:
            w = gm.pemenang
            if w.posisi != 64 or not w.sudah_menang: L("pemenang tidak di 64")
            if sum(p.sudah_menang for p in pem) != 1: L("pemenang lebih dari satu")
            if gm.peringkat()[0] is not w: L("peringkat pertama bukan pemenang")
            # setelah selesai, tidak boleh ada aksi yang mengubah state
            for f in (lambda: gm.jawab("A"), gm.kocok_dadu, gm.lanjut_setelah_hasil, gm.selesai_animasi, lambda: gm.kurangi_waktu(99)):
                f()
                if gm.state != SELESAI: L("state berubah setelah SELESAI")
            break
    else:
        L(f"permainan {g} tidak selesai")
    total += 1
    if random.random() < .3:
        gm.reset()
        if any(p.posisi != 1 or p.skor or p.sudah_menang for p in pem) or gm.state != MENJAWAB or gm.pemenang: L("reset tidak bersih")
print(f"{total} permainan fuzz (urutan aksi acak).")
print("MASALAH:" if masalah else "Tidak ada pelanggaran.")
for m in masalah: print(" -", m)
