<img width="819" height="82" alt="Screenshot 2026-11-29 201303" src="https://github.com/user-attachments/assets/56b1d1a9-e38e-4a80-949f-c5d6dd2d929d" />

<img width="1038" height="49" alt="Screenshot 2026-11-29 204021" src="https://github.com/user-attachments/assets/f53d7e64-3335-46b2-b683-19113b49ad21" />


# Hasil Uji Simulasi Massal - Ular Tangga Kuis v1.8

> **Terbaru (2 Desember 2026):** revisi aturan **versi 1.8**: soal Sejarah Indonesia muncul saat bidak berhenti di kepala ular (benar tetap, salah turun). Uji ulang 11.000 permainan (di bawah) dengan wasit aturan baru, fuzz logika 12.000 permainan, dan 72 uji logika. Ringkasan di [Revisi aturan ular versi 1.8](#revisi-aturan-ular-versi-18), laporan lengkap di [`docs/To Do/Bug report/uji-v1.8/`](To%20Do/Bug%20report/uji-v1.8/README.md).
>
> Sebelumnya (30 November 2026): optimalisasi dan uji menyeluruh **versi 1.7**: 11.000 permainan (di bawah), fuzz UI di 6 ukuran layar, uji memori, dan pemeriksaan 900 soal. Ringkasan di [Optimalisasi & uji versi 1.7](#optimalisasi--uji-versi-17), laporan lengkap di [`docs/To Do/Bug report/uji-v1.7/`](To%20Do/Bug%20report/uji-v1.7/README.md).
>
> Sebelumnya: uji ulang **versi 1.5**, 28.248 permainan + 400.000 frame UI. Ringkasannya di
> [Uji ulang versi 1.5](#uji-ulang-versi-15) dan laporan lengkapnya di [`docs/To Do/Bug report/uji-v1.5/`](To%20Do/Bug%20report/uji-v1.5/README.md).
>
> Sebelumnya: pencarian bug versi 1.4 (17.264 permainan + 400.000 frame UI) ada di
> [Pengujian pencarian bug](#pengujian-pencarian-bug-pc--android) dan [`docs/To Do/Bug report/`](To%20Do/Bug%20report/README.md).

## Rekap total pengujian (v1.4 – v1.8)

| Versi | Permainan penuh | Frame uji antarmuka (ketukan/tombol acak) |
| --- | ---: | ---: |
| v1.4 · uji awal: 3.960 permainan massal + 36 lewat tampilan | 3.996 | – |
| v1.4 · pencarian bug oleh tim ([laporan](To%20Do/Bug%20report/README.md)) | 17.264 | 400.000 |
| v1.5 · uji ulang tim ([laporan](To%20Do/Bug%20report/uji-v1.5/README.md)) | 28.248 | 400.000 |
| v1.6 · 3.960 massal + 3.000 fuzz logika + 4 lewat sentuhan ([laporan](To%20Do/Bug%20report/uji-v1.6/README.md)) | 6.964 | 60.000 |
| v1.7 · 11.000 massal + 12.000 fuzz logika + 48 lewat tampilan + 120 uji memori + 16 lewat sentuhan ([laporan](To%20Do/Bug%20report/uji-v1.7/README.md)) | 23.184 | 240.000 |
| v1.8 · aturan soal ular: 11.000 massal + 12.000 fuzz logika + 48 lewat tampilan + 60 uji memori + 24 lewat sentuhan ([laporan](To%20Do/Bug%20report/uji-v1.8/README.md)) | 23.132 | 60.000 |
| **Total** | **102.788** | **1.160.000** |

Hasil keseluruhan: **0 crash, 0 kesalahan aturan permainan**. Uji massal v1.8 saja melempar dadu 484.063 kali. Bug yang ditemukan di sepanjang pengujian (BUG-1 sampai BUG-9, AND-1 sampai AND-4b) sudah diperbaiki;
yang masih terbuka hanya uji di HP sungguhan (AND-4, KIN-1) dan SOAL-1 (opsional).
## Uji massal terbaru

<!-- uji_massal:mulai -->
Dijalankan 02-12-2026 dengan `python alat/uji_massal.py 10000` (seed 2026, 318 detik).

**11000 permainan penuh** dimainkan otomatis (1000 di antaranya lewat tombol Main Lagi), mencakup semua kombinasi 3 kesulitan x 3 kategori soal (Matematika, Penjas Orkes, Campuran) x 2 mode (Pass & Play, vs Bot) x 2-4 pemain. Bank soal yang sama dipakai untuk 54 permainan berturut-turut, sehingga soal benar-benar habis, dipinjam dari mapel lain, lalu diacak ulang.

Setiap giliran dicek oleh wasit independen: alur state, tingkat & mapel soal, soal tidak berulang, skor (+10 benar, +5 tangga), posisi akhir (dadu + pantulan + tangga), soal ular Sejarah di kepala ular (benar tetap, salah turun), urutan giliran, dadu terkunci sebelum jawaban benar, dan pemenang tepat di petak 64.

## Hasil: LULUS, 0 pelanggaran

## Statistik per kesulitan

| | Mudah | Sedang | Sulit |
| --- | --- | --- | --- |
| Permainan selesai | 3674 | 3663 | 3663 |
| Rata-rata putaran sampai ada pemenang | 25.4 | 25.5 | 29.5 |
| Median putaran | 24 | 23 | 24 |
| Rata-rata putaran, mode Pass & Play saja (peluang jawab sama, hanya papan yang beda) | 24.1 | 27.6 | 38.1 |
| Putaran terpanjang | 92 | 92 | 199 |
| Soal dijawab | 268444 | 268481 | 307568 |
| Bot menjawab benar (target) | 45.1% (45%) | 65.1% (65%) | 85.1% (85%) |
| Kena tangga per 100 langkah | 10.3 | 8.4 | 5.8 |
| Berhenti di kepala ular per 100 langkah | 7.1 | 10.0 | 17.3 |
| Soal ular dijawab benar (bertahan) | 45.1% | 51.3% | 58.7% |
| Soal ular diacak ulang | 0 | 27 | 221 |
| Langkah memantul di 64 | 11407 | 10791 | 9411 |
| Soal dipinjam dari mapel lain | 74957 | 75825 | 89931 |
| Bank soal tingkat itu diacak ulang | 1250 | 1250 | 1452 |
| Mode vs Bot: dimenangi bot | 51.7% | 76.8% | 92.3% |

Pemain manusia disimulasikan menjawab benar 55%, salah 35%, dan kehabisan waktu 10%.

## Sebaran dadu (keadilan)

| Angka | 1 | 2 | 3 | 4 | 5 | 6 |
| --- | --- | --- | --- | --- | --- | --- |
| Frekuensi | 16.64% | 16.62% | 16.77% | 16.55% | 16.74% | 16.69% |

Total 484063 lemparan; peluang teoretis tiap angka 1/6 = 16,67%.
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
| `alat/uji_massal.py 10000` | 11.000 permainan dengan wasit independen (di atas) | 0 pelanggaran |
| `alat/uji_simulasi.py 36` | 36 permainan lewat tampilan | 36/36 tanpa crash |
| `alat/uji_antarmuka.py` (v1.7) | 25 pemeriksaan input nama, tombol Back, area sentuh, keyboard, keluar-masuk aplikasi, F11, huruf di riwayat | 25/25 lulus di PC dan emulasi Android (3 ukuran) |
| `alat/uji_memori.py 60` (v1.7) | 60 permainan dalam satu proses | Stabil (PC +1,7 MB dari permainan ke-20 sampai ke-60), cache sprite tetap 29 |
| `alat/audit_soal.py` (v1.7) | Penulisan, kemiripan, sebaran kunci 900 soal | Bersih; kunci 25/25/25/25 per kelompok |
| GitHub Actions | APK dipasang dan dibuka di emulator Android 13 | terpasang, menu tampil |

## Kesimpulan

- Aturan main berjalan benar di semua kombinasi; tidak ada satu pun langkah yang berbeda dari hitungan wasit.
- Tingkat kesulitan terasa nyata: dengan peluang jawab yang sama, permainan Sulit rata-rata 2,6 kali lebih panjang dari
  Mudah (67,2 vs 26,7 putaran), karena pemain lebih sering kena ular (16,0 vs 7,2 per 100 langkah) dan lebih jarang naik tangga.
- Kepintaran bot sesuai rancangan (45% / 65% / 85%), dan makin sulit, bot makin sering menang melawan manusia.
- Dadu adil: tiap angka muncul 16,6-16,8% dari 726.754 lemparan (teori 16,67%).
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

---

## Uji ulang versi 1.5

| | |
| --- | --- |
| **Hari, tanggal** | Senin, 30 November 2026 |
| **Jam** | 11.23 – 11.37 WIB (04.23 – 04.37 UTC), simulasi berjalan sekitar 14 menit |
| **Versi game** | 1.5 (commit `7233fa1`) |
| **Lingkungan** | A: Python 3.13 + pygame 2.6.1 (SDL_ttf 2.20.1, sama dengan APK) · B: Python 3.10 + **pygame 2.1.0** (versi pygame di APK) |
| **Android** | Diemulasikan di 2400×1080, 1600×720, 1280×800, 800×480, 1080×2400, termasuk 2.891 kali keluar-masuk aplikasi |
| **Laporan lengkap** | [`docs/To Do/Bug report/uji-v1.5/README.md`](To%20Do/Bug%20report/uji-v1.5/README.md) (55 log, skrip, gambar) |

### Total simulasi

| Simulasi | Jumlah | Hasil |
| --- | --- | --- |
| Uji massal bawaan (`alat/uji_massal.py`), wasit independen | A: **11.000** + B: **2.200** permainan | 0 pelanggaran |
| Fuzz logika: aksi acak ke `GameManager`, 5 seed | **15.000 permainan** | 0 pelanggaran |
| Pemain simulasi mengetuk layar sampai menang (6 kombinasi lingkungan/layar) | **48 permainan** | 48/48 selesai |
| Fuzz antarmuka v1.5: klik, sentuh, teks aneh, Back, keluar-masuk aplikasi | 20 × 20.000 = **400.000 frame** | Tanpa crash |
| Uji logika bawaan (`alat/uji_logika.py`) | 66 × 2 lingkungan | A: 66/66 · B: 65/66 (beda ukuran huruf SDL_ttf lama, bukan bug di APK) |
| Uji antarmuka bawaan v1.5 (`alat/uji_antarmuka.py`) | 16 × 4 layar × 2 lingkungan | A: 16/16 · B: crash (ALAT-1) |
| Kasus tepi perbaikan v1.5 | 23 kasus × 3 layar × 2 lingkungan | A: 17/23 · B: 16/23 |
| Audit `soal.json` + verifikasi kunci Matematika | 900 + 300 soal | Bersih · 300/300 benar |
| **Total** | **28.248 permainan penuh + 400.000 frame UI** | **0 crash di game, 0 kesalahan logika** |

### Hasil

- **Game tidak pernah crash** dan **logika permainan tetap benar 100%** di 28.248 permainan, di PC dan emulasi Android.
- Dari 11.000 permainan: bot benar 45,2% / 65,1% / 85,0% (target 45/65/85), dan dadu adil 16,60–16,73% per angka dari 726.754 lemparan.
- Perbaikan v1.5 yang **terbukti berhasil**: BUG-1, BUG-2, BUG-3, BUG-5, AND-1, AND-3.
- **5 temuan baru**, tidak ada yang membuat game crash:

| Kode | Temuan | Dampak |
| --- | --- | --- |
| AND-4b | Penanganan keluar-masuk aplikasi **tidak aktif di APK**: pygame 2.1.0 belum punya `pygame.APP_WILLENTERBACKGROUND`, sehingga waktu soal tetap berjalan (30 → 25 detik) | Sedang | Diperbaiki |
| BUG-4b | Penyaring nama meloloskan `❤️ ☺ ✌ ⭐`, huruf Kiril, dan huruf Han, yang tampil sebagai □ | Rendah–sedang | Diperbaiki |
| ALAT-1 | `alat/uji_antarmuka.py` crash di pygame 2.1.0 | Rendah (alat uji) | Diperbaiki |
| BUG-6 | Area sentuh SUARA yang diperbesar menindih tepi atas kartu pemain 2 / 4 | Rendah | Diperbaiki |
| BUG-7 | Ketukan jawaban meleset sekitar 0,35 detik saat kartu soal meluncur masuk (sejak 1.4) | Rendah | Diperbaiki |

Detail, bukti, dan saran perbaikan ada di [`docs/To Do/Bug report/uji-v1.5/README.md`](To%20Do/Bug%20report/uji-v1.5/README.md#temuan-baru).

## Perbaikan versi 1.6

Kelima temuan di atas diperbaiki di **v1.6** (30 November 2026) dan diuji ulang: `alat/uji_antarmuka.py` kini 23 pemeriksaan
(23/23 di PC, 2400×1080, 800×480, 1600×720), kasus tepi tim `kasus_v15.py` naik dari 17/23 menjadi **23/23**, fuzz UI
3 × 20.000 frame tanpa crash, fuzz logika 3.000 permainan dan uji massal 3.960 permainan tanpa pelanggaran.
Detail: [`docs/To Do/Bug report/uji-v1.6/README.md`](To%20Do/Bug%20report/uji-v1.6/README.md).

## Optimalisasi & uji versi 1.7

Versi 1.7 (30 November 2026) mempercepat tampilan karena game terasa "slow motion" di HP. Android kini digambar di
layar logis 1280×720 lalu diperbesar SDL (`SCALED`), target 30 FPS, langkah waktu animasi tidak lagi dipotong, dan
panel, bohlam, kartu soal, serta rumus disimpan sebagai gambar siap tempel.

| Jalur (diukur `alat/ukur_kinerja.py`) | v1.6 | v1.7 |
| --- | --- | --- |
| Android 2400×1080, rata-rata semua layar | 10,75 ms/frame | **2,36 ms** (4,6×) |
| Android, layar permainan | 14,0 ms/frame | **1,94 ms** (7×) |
| PC dengan GPU, 1920×1080 | 19,13 ms/frame | **13,76 ms** |
| PC tanpa GPU | 10,62 ms/frame | **4,74 ms** |

Uji yang dijalankan ulang: uji logika 65/65, uji antarmuka **25/25** di 4 layar, uji massal 11.000 permainan
0 pelanggaran, fuzz logika 4 × 3.000 permainan 0 pelanggaran, kasus tepi tim 23/23, main lewat sentuhan di 4 layar,
uji simulasi 12 + 36 permainan, fuzz UI 240.000 frame di 6 ukuran layar tanpa crash, dan uji memori 60 permainan (stabil).
Ditemukan dan diperbaiki **BUG-8** (F11 / Alt+Enter crash di mode `SCALED`) dan **BUG-9** (panah `→` di riwayat tampil sebagai kotak karena tidak ada di font).

Semua **900 soal** diperiksa: penulisan bersih, tidak ada soal kembar, kunci A–D tepat 25 per kelompok, fakta Penjas
dan Sejarah dibaca satu per satu tanpa kunci yang salah, kunci Matematika tetap 300/300 (soal tidak berubah sejak v1.4).
Catatan opsional SOAL-1 (kunci sering pilihan terpanjang di Penjas & Sejarah) masih terbuka.
Detail: [`docs/To Do/Bug report/uji-v1.7/README.md`](To%20Do/Bug%20report/uji-v1.7/README.md).

## Revisi aturan ular versi 1.8

Versi 1.8 (2 Desember 2026) mengubah aturan ular. Sejarah Indonesia tidak lagi menjadi pilihan kategori; pilihannya kini
Matematika, Penjas Orkes, dan Campuran (Matematika + Penjas). Saat bidak **berhenti di kepala ular**, pemain yang sama
menjawab satu soal Sejarah Indonesia sesuai tingkat papan. **Benar:** +10 poin dan tetap di kepala ular. **Salah / waktu
habis:** turun ke ekor ular. Soal ular muncul satu kali setiap mendarat. Di kode, aturan ini memakai polymorphism baru
`petak.soal_tantangan()` (`Petak` → `None`, `PetakUlar` → `"Sejarah Indonesia"`).

| Uji | Hasil |
| --- | --- |
| `alat/uji_logika.py` (72 pemeriksaan, termasuk setiap kepala ular di 3 kesulitan × benar/salah/waktu habis) | 72/72 |
| `alat/uji_antarmuka.py` di PC, 2400×1080, 800×480, 1600×720 | 25/25 di keempat layar |
| `alat/uji_massal.py 10000` (wasit aturan soal ular) | 11.000 permainan, 0 pelanggaran |
| Fuzz logika v1.8, seed 11–14 | 4 × 3.000 permainan, 0 pelanggaran |
| Fuzz UI di PC, 2400×1080, 800×480 | 3 × 20.000 frame, tanpa crash |
| Kasus tepi tim, main lewat sentuhan, uji simulasi, uji memori | 23/23, semua ronde selesai, 48 permainan, stabil |

Ditemukan dan diperbaiki **UI-1** (baris status kartu soal ular terpotong). Dua skrip tim (`main_sentuh`, `fuzz_logika`)
disesuaikan dengan aturan baru (ALAT-4, ALAT-5). Karena pemain bisa bertahan di kepala ular, permainan lebih cepat:
Pass & Play tingkat Sulit rata-rata 38 putaran (v1.7: 67). Soal ular dijawab benar 45% (Mudah), 51% (Sedang), 59% (Sulit).
Detail: [`docs/To Do/Bug report/uji-v1.8/README.md`](To%20Do/Bug%20report/uji-v1.8/README.md).
