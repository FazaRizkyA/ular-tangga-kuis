# Hasil Uji Simulasi Massal - Ular Tangga Kuis v1.4

Dijalankan 29-11-2026 dengan `python alat/uji_massal.py 1000` (seed 2026, 21 detik).

**1100 permainan penuh** dimainkan otomatis (100 di antaranya lewat tombol Main Lagi), mencakup semua kombinasi 3 kesulitan x 4 kategori soal x 2 mode (Pass & Play, vs Bot) x 2-4 pemain. Bank soal yang sama dipakai untuk 72 permainan berturut-turut, sehingga soal benar-benar habis, dipinjam dari mapel lain, lalu diacak ulang.

Setiap giliran dicek oleh wasit independen: alur state, tingkat & mapel soal, soal tidak berulang, skor (+10 benar, +5 tangga), posisi akhir (dadu + pantulan + tangga/ular), urutan giliran, dadu terkunci sebelum jawaban benar, dan pemenang tepat di petak 64.

## Hasil: LULUS, 0 pelanggaran

## Statistik per kesulitan

| | Mudah | Sedang | Sulit |
| --- | --- | --- | --- |
| Permainan selesai | 369 | 370 | 361 |
| Rata-rata putaran sampai ada pemenang | 28.8 | 31.3 | 56.8 |
| Median putaran | 26 | 27 | 48 |
| Rata-rata putaran, mode Pass & Play saja (peluang jawab sama, hanya papan yang beda) | 28.3 | 31.2 | 67.4 |
| Putaran terpanjang | 112 | 130 | 222 |
| Soal dijawab | 30144 | 32771 | 58572 |
| Bot menjawab benar (target) | 45.8% (45%) | 64.8% (65%) | 85.0% (85%) |
| Kena tangga per 100 langkah | 10.4 | 8.8 | 4.4 |
| Kena ular per 100 langkah | 7.4 | 10.5 | 15.9 |
| Langkah memantul di 64 | 1179 | 931 | 464 |
| Soal dipinjam dari mapel lain | 13446 | 14747 | 28302 |
| Bank soal tingkat itu diacak ulang | 94 | 102 | 188 |
| Mode vs Bot: dimenangi bot | 45.8% | 71.7% | 80.9% |

Pemain manusia disimulasikan menjawab benar 55%, salah 35%, dan kehabisan waktu 10%.

## Sebaran dadu (keadilan)

| Angka | 1 | 2 | 3 | 4 | 5 | 6 |
| --- | --- | --- | --- | --- | --- | --- |
| Frekuensi | 16.65% | 16.50% | 16.82% | 16.56% | 16.78% | 16.70% |

Total 71031 lemparan; peluang teoretis tiap angka 1/6 = 16,67%.
