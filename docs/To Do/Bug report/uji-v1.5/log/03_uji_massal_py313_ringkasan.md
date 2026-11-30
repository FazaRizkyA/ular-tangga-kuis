<img width="819" height="82" alt="Screenshot 2026-11-29 201303" src="https://github.com/user-attachments/assets/56b1d1a9-e38e-4a80-949f-c5d6dd2d929d" />

<img width="1038" height="49" alt="Screenshot 2026-11-29 204021" src="https://github.com/user-attachments/assets/f53d7e64-3335-46b2-b683-19113b49ad21" />


# Hasil Uji Simulasi Massal - Ular Tangga Kuis v1.5

> **Baru:** hasil pengujian pencarian bug (PC & Android, 17.264 permainan + 400.000 frame UI) ada di
> [bagian paling bawah](#pengujian-pencarian-bug-pc--android) dan laporan lengkapnya di [`docs/To Do/Bug report/`](To%20Do/Bug%20report/README.md).

<!-- uji_massal:mulai -->
Dijalankan 30-11-2026 dengan `python alat/uji_massal.py 10000` (seed 2026, 202 detik).

**11000 permainan penuh** dimainkan otomatis (1000 di antaranya lewat tombol Main Lagi), mencakup semua kombinasi 3 kesulitan x 4 kategori soal x 2 mode (Pass & Play, vs Bot) x 2-4 pemain. Bank soal yang sama dipakai untuk 72 permainan berturut-turut, sehingga soal benar-benar habis, dipinjam dari mapel lain, lalu diacak ulang.

Setiap giliran dicek oleh wasit independen: alur state, tingkat & mapel soal, soal tidak berulang, skor (+10 benar, +5 tangga), posisi akhir (dadu + pantulan + tangga/ular), urutan giliran, dadu terkunci sebelum jawaban benar, dan pemenang tepat di petak 64.

## Hasil: LULUS, 0 pelanggaran

## Statistik per kesulitan

| | Mudah | Sedang | Sulit |
| --- | --- | --- | --- |
| Permainan selesai | 3669 | 3670 | 3661 |
| Rata-rata putaran sampai ada pemenang | 28.2 | 32.1 | 58.6 |
| Median putaran | 26 | 28 | 45 |
| Rata-rata putaran, mode Pass & Play saja (peluang jawab sama, hanya papan yang beda) | 26.7 | 33.7 | 67.2 |
| Putaran terpanjang | 112 | 250 | 484 |
| Soal dijawab | 296295 | 336303 | 602793 |
| Bot menjawab benar (target) | 45.2% (45%) | 65.1% (65%) | 85.0% (85%) |
| Kena tangga per 100 langkah | 10.5 | 8.4 | 4.5 |
| Kena ular per 100 langkah | 7.2 | 10.5 | 16.0 |
| Langkah memantul di 64 | 10699 | 9427 | 4965 |
| Soal dipinjam dari mapel lain | 130719 | 149972 | 284340 |
| Bank soal tingkat itu diacak ulang | 922 | 1049 | 1935 |
| Mode vs Bot: dimenangi bot | 53.0% | 71.0% | 75.9% |

Pemain manusia disimulasikan menjawab benar 55%, salah 35%, dan kehabisan waktu 10%.

## Sebaran dadu (keadilan)

| Angka | 1 | 2 | 3 | 4 | 5 | 6 |
| --- | --- | --- | --- | --- | --- | --- |
| Frekuensi | 16.62% | 16.63% | 16.72% | 16.71% | 16.73% | 16.60% |

Total 726754 lemparan; peluang teoretis tiap angka 1/6 = 16,67%.
<!-- uji_massal:selesai -->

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
| `alat/uji_antarmuka.py` (v1.5) | 16 pemeriksaan input nama, tombol Back, area sentuh, keyboard, keluar-masuk aplikasi | 16/16 lulus di PC dan emulasi Android |
| GitHub Actions | APK dipasang dan dibuka di emulator Android 13 | terpasang, menu tampil |

## Kesimpulan

- Aturan main berjalan benar di semua kombinasi; tidak ada satu pun langkah yang berbeda dari hitungan wasit.
- Tingkat kesulitan terasa nyata: dengan peluang jawab yang sama, permainan Sulit rata-rata 2,6 kali lebih panjang dari
  Mudah (69,5 vs 27,0 putaran), karena pemain lebih sering kena ular (16,0 vs 7,2 per 100 langkah) dan lebih jarang naik tangga.
- Kepintaran bot sesuai rancangan (45% / 65% / 85%), dan makin sulit, bot makin sering menang melawan manusia.
- Dadu adil: tiap angka muncul 16,6-16,8% dari 261.529 lemparan (teori 16,67%).
- Soal tidak pernah berulang walau dipakai ribuan giliran; saat soal satu mapel habis, soal dipinjam dari mapel lain pada
  tingkat yang sama, dan baru diacak ulang setelah 300 soal tingkat itu habis.

---

## Pengujian pencarian bug (PC & Android)

| | |
| --- | --- |
| **Hari, tanggal** | Minggu, 29 November 2026 |
| **Jam** | 22.48 – 23.42 WIB (15.48 – 16.42 UTC), sekitar 54 menit |
| **Versi game** | 1.4 |
| **Lingkungan** | Python 3.13 + pygame 2.6.1, dan Python 3.10 + pygame 2.1.0 (setara APK), tanpa layar (driver dummy) |
| **Android** | Diemulasikan (`IS_ANDROID = True`) di 2400×1080, 1600×720, 1280×800, 800×480, 1080×2400 |
| **Laporan lengkap** | [`docs/To Do/Bug report/README.md`](To%20Do/Bug%20report/README.md) (log mentah, gambar bukti, skrip) |

### Total simulasi

| Simulasi | Jumlah | Hasil |
| --- | --- | --- |
| Uji logika bawaan (`alat/uji_logika.py`) | 66 kasus × 3 kali | Semua lulus |
| Uji massal bawaan (`alat/uji_massal.py 1000`) | 1.100 permainan × 2 = **2.200 permainan** | 0 pelanggaran |
| Fuzz logika: aksi acak ke `GameManager`, termasuk klik di state yang salah | **15.000 permainan** | 0 pelanggaran |
| Pemain simulasi mengetuk layar (PC & Android) sampai menang, Main Lagi, Menu, Back | **64 permainan** | Semua selesai |
| Fuzz antarmuka: klik/sentuh, tombol, teks, gulir, QUIT, Back acak | 20 putaran × 20.000 = **400.000 frame** | Tanpa crash |
| Kasus tepi terarah (nama, emoji, tempel teks, Back, dialog, waktu habis) | 11 kasus × 4 putaran | 5 temuan |
| Verifikasi ulang kunci jawaban Matematika (sympy) | 300 soal | 300/300 benar |
| Audit isi `soal.json` | 900 soal | Bersih |
| **Total** | **17.264 permainan penuh + 400.000 frame UI** | **0 crash, 0 kesalahan logika** |

### Hasil

- **Tidak ada crash** di PC maupun Android, termasuk di Python 3.10 + pygame 2.1.0 seperti di APK.
- **Logika permainan benar 100%.** Posisi, skor, giliran, pantulan di 64, tangga/ular, pemenang, dan Main Lagi
  semuanya cocok dengan wasit independen.
- **Kunci jawaban benar.** 300/300 soal Matematika dihitung ulang dan cocok, dan tidak ada soal kembar atau terpotong di layar.
- **Ditemukan 5 bug kecil** di input nama dan **4 catatan Android**. Tidak ada yang membuat game crash:

| Kode | Temuan | Platform | Status v1.5 |
| --- | --- | --- | --- |
| BUG-1 | Nama pemain 1 = "Bot 1" di VS BOT: error muncul di kolom bot yang terkunci | PC & Android | Diperbaiki |
| BUG-2 | Nama dengan huruf lebar meluber keluar kolom | PC & Android | Diperbaiki |
| BUG-3 | Teks tempelan melewati batas 20 karakter | PC & Android | Diperbaiki |
| BUG-4 | Emoji di nama tampil sebagai kotak kosong | PC & Android | Diperbaiki |
| BUG-5 | Nama 12 huruf lebar hampir menabrak kolom PETAK di layar pemenang | PC & Android | Diperbaiki |
| AND-1 | Tombol Back di Menu Utama tidak bereaksi | Android | Diperbaiki |
| AND-2 | Target sentuh kecil (tombol SUARA sekitar 14 dp, pedoman 48 dp) | Android | Diperbaiki sebagian (area sentuh diperbesar) |
| AND-3 | Posisi panel keyboard memakai koordinat logis | Android | Diperbaiki |
| AND-4 | Perlu dicoba di HP: keluar lalu masuk lagi ke aplikasi | Android | Penanganan ditambahkan, tinggal dicoba di HP |

**Perbaikan v1.5 (30 November 2026):** semua temuan di atas diperbaiki dan diuji ulang dengan `alat/uji_antarmuka.py`
(16/16 lulus di PC dan emulasi Android), ditambah uji massal 3.960 permainan dan fuzz UI ulang tanpa crash. Gambar
sebelum dan sesudah ada di [laporan bug](To%20Do/Bug%20report/README.md#status-perbaikan-v15).

Detail, langkah reproduksi, gambar bukti, dan saran perbaikan ada di [`docs/To Do/Bug report/README.md`](To%20Do/Bug%20report/README.md).

> Catatan: sejak v1.5, `alat/uji_massal.py` hanya mengganti bagian di antara penanda `uji_massal:mulai` dan
> `uji_massal:selesai`, sehingga bagian pencarian bug ini tidak lagi tertimpa saat skrip dijalankan ulang.
