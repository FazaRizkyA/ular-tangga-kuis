"""Uji simulasi massal: ribuan permainan penuh dimainkan otomatis.

Setiap langkah dibandingkan dengan "wasit independen" (kode di file ini yang
menghitung sendiri hasil yang benar), bukan sekadar dicek tidak crash:

- alur state: MENJAWAB -> HASIL_JAWABAN -> MENUNGGU_DADU -> BERGERAK -> giliran berikut
- soal: tingkat = kesulitan papan, mapel sesuai pilihan (kecuali dipinjam),
  tidak ada soal berulang sampai seluruh soal tingkat itu habis
- skor: benar +10, tangga +5, salah/waktu habis 0, tidak pernah negatif
- gerak: posisi akhir = langkah dadu + pantulan di 64 + efek tangga/ular
- giliran berputar urut; dadu terkunci sebelum jawaban benar (anti-curang)
- pemenang hanya yang mendarat tepat di 64; Main Lagi mengembalikan posisi & skor

Hasil ringkas ditulis ke docs/HASIL_UJI.md.
Jalankan dari folder source_code:  python alat/uji_massal.py [jumlah_permainan]
"""
import datetime
import os
import random
import statistics
import sys
import time
from collections import Counter, defaultdict

AKAR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, AKAR)
os.chdir(AKAR)
os.environ.setdefault("SDL_VIDEODRIVER", "dummy")

import pygame  # noqa: E402

pygame.init()
from config import KESULITAN, KATEGORI, KATEGORI_CAMPURAN, KATEGORI_ULAR, JUMLAH_PETAK, SKOR_BENAR, BONUS_TANGGA, VERSI  # noqa: E402
from game import GameManager, MENJAWAB, HASIL_JAWABAN, MENUNGGU_DADU, BERGERAK, SELESAI  # noqa: E402
from papan import Papan  # noqa: E402
from pemain import Pemain, Bot  # noqa: E402
from soal import BankSoal  # noqa: E402
from dadu import Dadu  # noqa: E402

JUMLAH = int(sys.argv[1]) if len(sys.argv) > 1 else 3600
BATAS_GILIRAN = 20000
SEED = 2026
random.seed(SEED)

pelanggaran = []
statistik = defaultdict(lambda: defaultdict(list))
hitung = defaultdict(Counter)


def langgar(pesan):
    if len(pelanggaran) < 50:
        pelanggaran.append(pesan)
    else:
        pelanggaran.append(None)


def posisi_wasit(awal, langkah, tangga, ular):
    """Wasit independen: posisi akhir, jalur, dan jenis efek."""
    pos, arah, jalur = awal, 1, []
    for _ in range(langkah):
        if pos == JUMLAH_PETAK:
            arah = -1
        pos += arah
        jalur.append(pos)
    efek = None
    if pos in tangga:
        pos, efek = tangga[pos], "tangga"
    elif pos in ular:
        pos, efek = ular[pos], "ular"
    return pos, jalur, efek


def periksa_soal_ular(gm, p, kepala, ekor, bank, terlihat, label, tingkat):
    """v1.8: di kepala ular pemain yang sama menjawab soal Sejarah.
    Benar: tetap di kepala ular, +10. Salah / waktu habis: turun ke ekor."""
    kunci_ular = (tingkat, "ular")
    if gm.state != MENJAWAB or not gm.soal_ular or gm.pemain_aktif is not p:
        langgar(f"{label}: di kepala ular {kepala} tidak muncul soal ular ({gm.state})")
        return
    if gm.petak_ular != (kepala, ekor):
        langgar(f"{label}: petak ular {gm.petak_ular}, wasit {(kepala, ekor)}")
    soal = gm.soal_aktif
    if bank.baru_diacak:
        terlihat[kunci_ular].clear()
        hitung[tingkat]["soal ular diacak ulang"] += 1
    if soal.kategori != KATEGORI_ULAR or soal.tingkat != tingkat:
        langgar(f"{label}: soal ular {soal.id} {soal.kategori}/{soal.tingkat}")
    if soal.id in terlihat[kunci_ular]:
        langgar(f"{label}: soal ular {soal.id} berulang sebelum habis")
    terlihat[kunci_ular].add(soal.id)
    if gm.kocok_dadu() is not None:
        langgar(f"{label}: dadu bisa dikocok saat soal ular")
    skor0 = p.skor
    if p.is_bot():
        gm.jawab(p.pilih_jawaban(soal))
    else:
        r = random.random()
        if r < 0.10:
            gm.kurangi_waktu(31)
        elif r < 0.55:
            gm.jawab(soal.kunci)
        else:
            gm.jawab(next(h for h in "ABCD" if h != soal.kunci))
    benar = gm.benar_terakhir
    hitung[tingkat]["soal ular benar" if benar else "soal ular salah"] += 1
    if p.posisi != kepala or gm.state != HASIL_JAWABAN:
        langgar(f"{label}: setelah menjawab soal ular posisi {p.posisi} state {gm.state}")
    if p.skor != skor0 + (SKOR_BENAR if benar else 0):
        langgar(f"{label}: skor soal ular {p.skor}")
    gm.lanjut_setelah_hasil()
    seharusnya = kepala if benar else ekor
    if p.posisi != seharusnya:
        langgar(f"{label}: soal ular {'benar' if benar else 'salah'} posisi {p.posisi}, wasit {seharusnya}")
    if gm.state != MENJAWAB or gm.soal_ular or gm.pemain_aktif is p and len(gm.pemain) > 1:
        langgar(f"{label}: setelah soal ular giliran tidak pindah ({gm.state})")


def main_satu(gm, papan, bank, terlihat, label, mode):
    """Memainkan satu permainan sampai selesai sambil memeriksa semua aturan."""
    tangga, ular = papan.tangga, papan.ular
    pemain = gm.pemain
    n = len(pemain)
    urutan = 0
    giliran = 0
    while gm.state != SELESAI:
        giliran += 1
        if giliran > BATAS_GILIRAN:
            langgar(f"{label}: permainan tidak selesai dalam {BATAS_GILIRAN} giliran")
            return None
        p = gm.pemain_aktif
        if p is not pemain[urutan % n]:
            langgar(f"{label}: urutan giliran salah")
        if gm.state != MENJAWAB:
            langgar(f"{label}: awal giliran bukan MENJAWAB ({gm.state})")
        soal = gm.soal_aktif
        tingkat = papan.kesulitan
        if bank.baru_diacak:
            terlihat[tingkat].clear()
            hitung[tingkat]["bank diacak ulang"] += 1
        if soal.tingkat != tingkat:
            langgar(f"{label}: soal {soal.id} tingkat {soal.tingkat}, papan {tingkat}")
        if soal.kategori not in KATEGORI:
            langgar(f"{label}: soal giliran {soal.id} bermapel {soal.kategori}")
        if gm.kategori != KATEGORI_CAMPURAN and soal.kategori != gm.kategori:
            if bank.dipinjam:
                hitung[tingkat]["soal dipinjam dari mapel lain"] += 1
            else:
                langgar(f"{label}: soal {soal.id} mapel {soal.kategori}, dipilih {gm.kategori}")
        if soal.id in terlihat[tingkat]:
            langgar(f"{label}: soal {soal.id} berulang sebelum bank habis")
        terlihat[tingkat].add(soal.id)

        # anti-curang: dadu terkunci sebelum menjawab
        if random.random() < 0.05 and gm.kocok_dadu() is not None:
            langgar(f"{label}: dadu bisa dikocok sebelum menjawab")

        skor0, pos0 = p.skor, p.posisi
        if p.is_bot():
            gm.jawab(p.pilih_jawaban(soal))
            hitung[tingkat]["jawaban bot"] += 1
        else:
            r = random.random()
            if r < 0.10:
                gm.kurangi_waktu(31)
                hitung[tingkat]["waktu habis"] += 1
            elif r < 0.65:
                gm.jawab(soal.kunci)
            else:
                gm.jawab(next(h for h in "ABCD" if h != soal.kunci))
        if gm.state != HASIL_JAWABAN:
            langgar(f"{label}: setelah menjawab state {gm.state}")
        benar = gm.benar_terakhir
        if benar != (gm.jawaban_terakhir == soal.kunci):
            langgar(f"{label}: hasil jawaban soal {soal.id} salah dinilai")
        hitung[tingkat]["jawaban benar" if benar else "jawaban salah"] += 1
        if p.is_bot():
            hitung[tingkat]["bot benar"] += int(benar)
        if p.skor != skor0 + (SKOR_BENAR if benar else 0):
            langgar(f"{label}: skor setelah jawaban {p.skor}, seharusnya {skor0 + (SKOR_BENAR if benar else 0)}")
        gm.lanjut_setelah_hasil()
        if not benar:
            if p.posisi != pos0:
                langgar(f"{label}: bidak bergerak padahal jawaban salah")
            if gm.state not in (MENJAWAB,):
                langgar(f"{label}: jawaban salah tidak langsung ganti giliran ({gm.state})")
            urutan += 1
            continue
        if gm.state != MENUNGGU_DADU:
            langgar(f"{label}: jawaban benar tapi dadu tidak terbuka ({gm.state})")
        nilai = gm.kocok_dadu()
        if nilai not in range(1, 7):
            langgar(f"{label}: nilai dadu {nilai}")
            return None
        hitung[tingkat][f"dadu {nilai}"] += 1
        if gm.kocok_dadu() is not None:
            langgar(f"{label}: dadu bisa dikocok dua kali")
        akhir, jalur, efek = posisi_wasit(pos0, nilai, tangga, ular)
        if efek == "ular":
            akhir = jalur[-1]  # v1.8: belum turun, menunggu soal ular
        if gm.state != BERGERAK:
            langgar(f"{label}: setelah kocok state {gm.state}")
        if p.posisi != akhir:
            langgar(f"{label}: dari {pos0} dadu {nilai} posisi {p.posisi}, wasit {akhir}")
        if gm.info_gerak["jalur"] != jalur:
            langgar(f"{label}: jalur {gm.info_gerak['jalur']} != {jalur}")
        bonus = BONUS_TANGGA if efek == "tangga" else 0
        if p.skor != skor0 + SKOR_BENAR + bonus:
            langgar(f"{label}: skor setelah gerak {p.skor}")
        if not 1 <= p.posisi <= JUMLAH_PETAK or p.skor < 0:
            langgar(f"{label}: posisi/skor di luar batas ({p.posisi}, {p.skor})")
        if efek:
            hitung[tingkat][f"kena {efek}"] += 1
        if max(jalur) == JUMLAH_PETAK and jalur[-1] != JUMLAH_PETAK:
            hitung[tingkat]["memantul"] += 1
        gm.selesai_animasi()
        if efek == "ular":
            periksa_soal_ular(gm, p, akhir, ular[akhir], bank, terlihat, label, tingkat)
            urutan += 1
            continue
        if gm.soal_ular:
            langgar(f"{label}: soal ular muncul padahal tidak di kepala ular ({akhir})")
        if akhir == JUMLAH_PETAK:
            if gm.state != SELESAI or gm.pemenang is not p:
                langgar(f"{label}: mendarat di 64 tapi tidak menang")
        else:
            if gm.state == SELESAI:
                langgar(f"{label}: menang padahal di petak {akhir}")
            urutan += 1
    if gm.pemenang is None or gm.pemenang.posisi != JUMLAH_PETAK:
        langgar(f"{label}: pemenang tidak di petak 64")
    if not any("MENANG" in t for _, t in gm.log):
        langgar(f"{label}: Game Log tidak mencatat pemenang")
    menang_bot = gm.pemenang.is_bot()
    statistik[papan.kesulitan]["giliran"].append(giliran)
    statistik[papan.kesulitan]["putaran"].append(-(-giliran // n))
    if mode == "pass":
        statistik[papan.kesulitan]["putaran pass"].append(-(-giliran // n))
    hitung[papan.kesulitan]["permainan"] += 1
    if mode == "bot":
        hitung[papan.kesulitan]["vs bot dimenangi bot" if menang_bot else "vs bot dimenangi manusia"] += 1
    return giliran


def jalankan():
    mulai = time.time()
    kombinasi = [(k, kat, mode, j) for k in KESULITAN for kat in [*KATEGORI, KATEGORI_CAMPURAN]
                 for mode in ("pass", "bot") for j in (2, 3, 4)]
    total = 0
    main_lagi = 0
    for i in range(JUMLAH):
        kesulitan, kategori, mode, jumlah = kombinasi[i % len(kombinasi)]
        if i % len(kombinasi) == 0:
            # satu "sesi" = bank soal yang sama dipakai untuk 72 permainan berturut-turut,
            # sehingga soal benar-benar habis lalu dipinjam / diacak ulang
            bank = BankSoal()
            ok, pesan = bank.muat("soal.json")
            if not ok:
                langgar(f"bank soal gagal dimuat: {pesan}")
                break
            terlihat = defaultdict(set)
        papan = Papan(kesulitan)
        akurasi = KESULITAN[kesulitan]["akurasi_bot"]
        daftar = [Bot(f"B{x}", (0, 0, 0), x + 1, akurasi) if mode == "bot" and x > 0
                  else Pemain(f"P{x}", (0, 0, 0), x + 1) for x in range(jumlah)]
        gm = GameManager(papan, bank, Dadu(), kategori)
        gm.mulai_permainan(daftar)
        label = f"#{i + 1} {kesulitan}/{kategori}/{mode}/{jumlah}p"
        try:
            if main_satu(gm, papan, bank, terlihat, label, mode) is None:
                continue
            total += 1
            if i % 10 == 0:  # Main Lagi pada sebagian permainan
                gm.reset()
                main_lagi += 1
                if any(p.posisi != 1 or p.skor != 0 for p in gm.pemain) or gm.pemenang is not None:
                    langgar(f"{label}: Main Lagi tidak mengembalikan posisi/skor")
                if main_satu(gm, papan, bank, terlihat, label + " (Main Lagi)", mode) is not None:
                    total += 1
        except Exception as e:  # crash = pelanggaran
            langgar(f"{label}: CRASH {type(e).__name__}: {e}")
    return total, main_lagi, time.time() - mulai


def tulis_laporan(total, main_lagi, durasi):
    jumlah_langgar = len(pelanggaran)
    baris = [
        f"# Hasil Uji Simulasi Massal - Ular Tangga Kuis v{VERSI}",
        "",
        f"Dijalankan {datetime.date.today():%d-%m-%Y} dengan `python alat/uji_massal.py {JUMLAH}` "
        f"(seed {SEED}, {durasi:.0f} detik).",
        "",
        f"**{total} permainan penuh** dimainkan otomatis ({main_lagi} di antaranya lewat tombol Main Lagi), "
        "mencakup semua kombinasi 3 kesulitan x 3 kategori soal (Matematika, Penjas Orkes, Campuran) x 2 mode (Pass & Play, vs Bot) x 2-4 pemain. "
        "Bank soal yang sama dipakai untuk 54 permainan berturut-turut, sehingga soal benar-benar habis, "
        "dipinjam dari mapel lain, lalu diacak ulang.",
        "",
        "Setiap giliran dicek oleh wasit independen: alur state, tingkat & mapel soal, soal tidak berulang, "
        "skor (+10 benar, +5 tangga), posisi akhir (dadu + pantulan + tangga), soal ular Sejarah di kepala ular (benar tetap, salah turun), urutan giliran, dadu terkunci "
        "sebelum jawaban benar, dan pemenang tepat di petak 64.",
        "",
        f"## Hasil: {'LULUS, 0 pelanggaran' if jumlah_langgar == 0 else f'{jumlah_langgar} PELANGGARAN'}",
        "",
    ]
    if pelanggaran:
        baris += [f"- {p}" for p in pelanggaran if p] + [""]
    baris += ["## Statistik per kesulitan", "",
              "| | Mudah | Sedang | Sulit |", "| --- | --- | --- | --- |"]

    def sel(fungsi):
        return " | ".join(fungsi(k) for k in KESULITAN)

    def rata(k, kunci):
        data = statistik[k][kunci]
        return f"{statistics.mean(data):.1f}" if data else "-"

    def median(k, kunci):
        data = statistik[k][kunci]
        return f"{statistics.median(data):.0f}" if data else "-"

    def persen(a, b):
        return f"{100 * a / b:.1f}%" if b else "-"

    def per_langkah(k, kunci):
        langkah = sum(hitung[k][f"dadu {d}"] for d in range(1, 7))
        return f"{100 * hitung[k][kunci] / langkah:.1f}" if langkah else "-"

    baris += [
        f"| Permainan selesai | {sel(lambda k: str(hitung[k]['permainan']))} |",
        f"| Rata-rata putaran sampai ada pemenang | {sel(lambda k: rata(k, 'putaran'))} |",
        f"| Median putaran | {sel(lambda k: median(k, 'putaran'))} |",
        f"| Rata-rata putaran, mode Pass & Play saja (peluang jawab sama, hanya papan yang beda) | {sel(lambda k: rata(k, 'putaran pass'))} |",
        f"| Putaran terpanjang | {sel(lambda k: str(max(statistik[k]['putaran'], default=0)))} |",
        f"| Soal dijawab | {sel(lambda k: str(hitung[k]['jawaban benar'] + hitung[k]['jawaban salah']))} |",
        f"| Bot menjawab benar (target) | {sel(lambda k: persen(hitung[k]['bot benar'], hitung[k]['jawaban bot']) + ' (' + str(int(KESULITAN[k]['akurasi_bot'] * 100)) + '%)')} |",
        f"| Kena tangga per 100 langkah | {sel(lambda k: per_langkah(k, 'kena tangga'))} |",
        f"| Berhenti di kepala ular per 100 langkah | {sel(lambda k: per_langkah(k, 'kena ular'))} |",
        f"| Soal ular dijawab benar (bertahan) | {sel(lambda k: persen(hitung[k]['soal ular benar'], hitung[k]['soal ular benar'] + hitung[k]['soal ular salah']))} |",
        f"| Soal ular diacak ulang | {sel(lambda k: str(hitung[k]['soal ular diacak ulang']))} |",
        f"| Langkah memantul di 64 | {sel(lambda k: str(hitung[k]['memantul']))} |",
        f"| Soal dipinjam dari mapel lain | {sel(lambda k: str(hitung[k]['soal dipinjam dari mapel lain']))} |",
        f"| Bank soal tingkat itu diacak ulang | {sel(lambda k: str(hitung[k]['bank diacak ulang']))} |",
        f"| Mode vs Bot: dimenangi bot | {sel(lambda k: persen(hitung[k]['vs bot dimenangi bot'], hitung[k]['vs bot dimenangi bot'] + hitung[k]['vs bot dimenangi manusia']))} |",
        "",
        "Pemain manusia disimulasikan menjawab benar 55%, salah 35%, dan kehabisan waktu 10%.",
        "",
        "## Sebaran dadu (keadilan)", "",
        "| Angka | " + " | ".join(str(d) for d in range(1, 7)) + " |",
        "| --- |" + " --- |" * 6,
    ]
    total_dadu = Counter()
    for k in KESULITAN:
        for d in range(1, 7):
            total_dadu[d] += hitung[k][f"dadu {d}"]
    semua = sum(total_dadu.values()) or 1
    baris.append("| Frekuensi | " + " | ".join(f"{100 * total_dadu[d] / semua:.2f}%" for d in range(1, 7)) + " |")
    baris += ["", f"Total {semua} lemparan; peluang teoretis tiap angka 1/6 = 16,67%.", ""]
    # Hanya bagian di antara penanda yang diganti, sehingga catatan lain di
    # docs/HASIL_UJI.md (mis. laporan pencarian bug dari anggota tim) tidak hilang.
    MULAI, SELESAI_ = "<!-- uji_massal:mulai -->", "<!-- uji_massal:selesai -->"
    isi = "\n".join(baris[2:]).rstrip() + "\n"
    path = os.path.join("docs", "HASIL_UJI.md")
    os.makedirs("docs", exist_ok=True)
    lama = open(path, encoding="utf-8").read() if os.path.exists(path) else ""
    if MULAI in lama and SELESAI_ in lama:
        awal, sisa = lama.split(MULAI, 1)
        akhir = sisa.split(SELESAI_, 1)[1]
        baru = f"{awal}{MULAI}\n{isi}{SELESAI_}{akhir}"
    else:
        baru = f"{baris[0]}\n\n{MULAI}\n{isi}{SELESAI_}\n"
    with open(path, "w", encoding="utf-8") as f:
        f.write(baru)
    return "\n".join(baris)


if __name__ == "__main__":
    total, main_lagi, durasi = jalankan()
    print(tulis_laporan(total, main_lagi, durasi))
    if pelanggaran:
        print(f"\n{len(pelanggaran)} PELANGGARAN")
        sys.exit(1)
    print("\nSEMUA PERMAINAN LULUS")
