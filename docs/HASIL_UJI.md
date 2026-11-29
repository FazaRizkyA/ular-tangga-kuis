<img width="819" height="82" alt="Screenshot 2026-11-29 201303" src="https://github.com/user-attachments/assets/56b1d1a9-e38e-4a80-949f-c5d6dd2d929d" />

<img width="1038" height="49" alt="Screenshot 2026-11-29 204021" src="https://github.com/user-attachments/assets/f53d7e64-3335-46b2-b683-19113b49ad21" />


# Hasil Uji Simulasi Massal - Ular Tangga Kuis v1.4

Dijalankan 29-11-2026 dengan `python alat/uji_massal.py 3600` (seed 2026, 208 detik).

**3960 permainan penuh** dimainkan otomatis (360 di antaranya lewat tombol Main Lagi), mencakup semua kombinasi 3 kesulitan x 4 kategori soal x 2 mode (Pass & Play, vs Bot) x 2-4 pemain. Bank soal yang sama dipakai untuk 72 permainan berturut-turut, sehingga soal benar-benar habis, dipinjam dari mapel lain, lalu diacak ulang.

Setiap giliran dicek oleh wasit independen: alur state, tingkat & mapel soal, soal tidak berulang, skor (+10 benar, +5 tangga), posisi akhir (dadu + pantulan + tangga/ular), urutan giliran, dadu terkunci sebelum jawaban benar, dan pemenang tepat di petak 64.

## Hasil: LULUS, 0 pelanggaran

## Statistik per kesulitan

| | Mudah | Sedang | Sulit |
| --- | --- | --- | --- |
| Permainan selesai | 1320 | 1320 | 1320 |
| Rata-rata putaran sampai ada pemenang | 28.2 | 31.7 | 58.8 |
| Median putaran | 26 | 27 | 45 |
| Rata-rata putaran, mode Pass & Play saja (peluang jawab sama, hanya papan yang beda) | 27.0 | 32.9 | 69.5 |
| Putaran terpanjang | 112 | 162 | 484 |
| Soal dijawab | 107105 | 119568 | 218676 |
| Bot menjawab benar (target) | 45.3% (45%) | 65.3% (65%) | 84.8% (85%) |
| Kena tangga per 100 langkah | 10.5 | 8.5 | 4.5 |
| Kena ular per 100 langkah | 7.2 | 10.5 | 16.0 |
| Langkah memantul di 64 | 4025 | 3422 | 1788 |
| Soal dipinjam dari mapel lain | 46990 | 53709 | 103375 |
| Bank soal tingkat itu diacak ulang | 333 | 369 | 702 |
| Mode vs Bot: dimenangi bot | 53.3% | 70.2% | 77.3% |

Pemain manusia disimulasikan menjawab benar 55%, salah 35%, dan kehabisan waktu 10%.

## Sebaran dadu (keadilan)

| Angka | 1 | 2 | 3 | 4 | 5 | 6 |
| --- | --- | --- | --- | --- | --- | --- |
| Frekuensi | 16.59% | 16.65% | 16.70% | 16.75% | 16.71% | 16.59% |

Total 261529 lemparan; peluang teoretis tiap angka 1/6 = 16,67%.

## Uji lewat tampilan game (App + render)

`python alat/uji_simulasi.py 36` memainkan **36 permainan penuh** lewat kelas `App` yang sesungguhnya (update dan render
layar setiap frame, animasi dadu 3D dan bidak, kartu soal dengan rumus), mencakup semua kombinasi 3 kesulitan x 4
kategori x 2-4 pemain, bergantian Pass & Play dan vs Bot. Hasil: **36/36 selesai sampai layar pemenang, tanpa crash
dan tanpa pesan error** (total sekitar 460 ribu frame, 13 menit).

## Uji lain yang ikut dijalankan

| Alat | Isi | Hasil |
| --- | --- | --- |
| `alat/uji_logika.py` | 65 pemeriksaan: aturan main, kesulitan, 900 soal (jumlah, kunci seimbang, tidak kembar, muat di kartu), soal tidak berulang, exception handling, letak tangga | 65/65 lulus |
| `alat/uji_massal.py` | 3.960 permainan dengan wasit independen (di atas) | 0 pelanggaran |
| `alat/uji_simulasi.py 36` | 36 permainan lewat tampilan | 36/36 tanpa crash |
| GitHub Actions | APK dipasang dan dibuka di emulator Android 13 | terpasang, menu v1.4 tampil |

## Kesimpulan

- Aturan main berjalan benar di semua kombinasi; tidak ada satu pun langkah yang berbeda dari hitungan wasit.
- Tingkat kesulitan terasa nyata: dengan peluang jawab yang sama, permainan Sulit rata-rata 2,6 kali lebih panjang dari
  Mudah (69,5 vs 27,0 putaran), karena pemain lebih sering kena ular (16,0 vs 7,2 per 100 langkah) dan lebih jarang naik tangga.
- Kepintaran bot sesuai rancangan (45% / 65% / 85%), dan makin sulit, bot makin sering menang melawan manusia.
- Dadu adil: tiap angka muncul 16,6-16,8% dari 261.529 lemparan (teori 16,67%).
- Soal tidak pernah berulang walau dipakai ribuan giliran; saat soal satu mapel habis, soal dipinjam dari mapel lain pada
  tingkat yang sama, dan baru diacak ulang setelah 300 soal tingkat itu habis.
