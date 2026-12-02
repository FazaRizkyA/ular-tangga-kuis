# Laporan Bug & Hasil Simulasi Pengujian (v1.4)

| | |
| --- | --- |
| **Hari, tanggal** | Minggu, 29 November 2026 |
| **Jam** | 22.48 – 23.42 WIB (15.48 – 16.42 UTC), sekitar 54 menit |
| **Versi game** | 1.4 |
| **Platform diuji** | PC (Windows/Linux) dan Android (emulasi) |
| **Total** | **17.264 permainan penuh + 400.000 frame UI**, 0 crash, 0 kesalahan logika |
| **Ringkasan juga di** | [`docs/HASIL_UJI.md`](../../HASIL_UJI.md#pengujian-pencarian-bug-pc--android) |

Pengujian dilakukan sebanyak mungkin untuk mencari bug atau error: logika permainan, bank soal,
tampilan/input, dan versi Android. Isi folder ini:

| Folder | Isi |
| --- | --- |
| [`log/`](log/) | Keluaran mentah setiap simulasi, lengkap |
| [`gambar/`](gambar/) | Tangkapan layar bukti bug |
| [`skrip/`](skrip/) | Skrip uji yang dipakai, bisa dijalankan ulang (cara di bagian bawah) |

> Folder ini berada di `docs/`, yang sudah dikecualikan dari APK (`buildozer.spec`) dan tidak dibawa installer Windows.

---

## Ringkasan

- **Tidak ada crash** di PC maupun Android.
- **Logika permainan bersih.** Posisi, skor, giliran, pantulan di 64, tangga/ular, pemenang, dan Main Lagi
  cocok 100% dengan wasit independen.
- **Bank soal bersih.** Kunci jawaban **300/300 soal Matematika terverifikasi benar** dengan perhitungan
  ulang yang terpisah dari kode game.
- **5 bug kecil** di tampilan/input nama, **4 catatan khusus Android**, dan 1 catatan kualitas soal.

## To Do (daftar perbaikan)

> **Status 30 November 2026 (v1.5):** 9 dari 10 butir sudah diperbaiki dan diuji ulang. Detailnya ada di
> [Status perbaikan v1.5](#status-perbaikan-v15). Sisa: uji AND-4 di HP sungguhan dan SOAL-1 (opsional).
>
> **Uji ulang v1.5 (30 November 2026, 11.23–11.37 WIB, 28.248 permainan + 400.000 frame UI):** 0 crash, 0 kesalahan
> logika, tetapi ditemukan **5 butir baru** (di bawah). Laporan lengkap: [`uji-v1.5/README.md`](uji-v1.5/README.md).

Urut dari yang paling berdampak bagi pemain.

- [x] **BUG-1** Nama pemain 1 = `Bot 1` di mode VS BOT: error muncul di kolom bot yang tidak bisa diedit · *diperbaiki v1.5*
- [x] **BUG-2** Nama dengan huruf lebar meluber keluar kolom dan menimpa pesan error · *diperbaiki v1.5*
- [x] **BUG-3** Teks tempelan / keyboard prediktif melewati batas ketik 20 karakter · *diperbaiki v1.5*
- [x] **BUG-4** Emoji diterima sebagai nama tetapi tampil sebagai kotak kosong (□□) · *diperbaiki sebagian v1.5, lihat BUG-4b*
- [x] **BUG-5** Nama 12 huruf lebar hampir menabrak kolom PETAK di tabel peringkat · *diperbaiki v1.5*
- [x] **AND-1** Tombol Back di Menu Utama tidak melakukan apa-apa · *diperbaiki v1.5*
- [x] **AND-2** Target sentuh terlalu kecil (tombol SUARA, tombol jawaban) dibanding pedoman Android 48 dp · *diperbaiki sebagian v1.5*
- [x] **AND-3** Posisi panel keyboard (`set_text_input_rect`) memakai koordinat logis, bukan piksel layar · *diperbaiki v1.5*
- [ ] **AND-4** Uji di HP sungguhan: tampilan setelah aplikasi diminimalkan lalu dibuka lagi · *penanganan ditambahkan v1.5, tinggal dicoba di HP* · *penanganan belum aktif di APK, lihat AND-4b*
- [ ] **SOAL-1** (opsional) Kunci Penjas & Sejarah sering berupa pilihan terpanjang · *belum dikerjakan*

Temuan uji ulang v1.5 ([detail](uji-v1.5/README.md#temuan-baru)):

- [x] **AND-4b** Penanganan keluar-masuk aplikasi tidak aktif di APK: pygame 2.1.0 belum punya `pygame.APP_WILLENTERBACKGROUND`, jadi `getattr(..., -1)` tidak pernah cocok · *diperbaiki v1.6 (cadangan `0x103`/`0x104`/`0x106`)*
- [x] **BUG-4b** Penyaring huruf meloloskan `❤️ ☺ ✌ ⭐`, huruf Kiril, dan huruf Han (tampil □), karena `Font.metrics()` mengembalikan ukuran glyph pengganti, bukan `None` · *diperbaiki v1.6 (dibandingkan dengan glyph pengganti)*
- [x] **ALAT-1** `alat/uji_antarmuka.py` crash di pygame 2.1.0 (`AttributeError: APP_WILLENTERBACKGROUND`) · *diperbaiki v1.6*
- [x] **BUG-6** Area sentuh SUARA yang diperbesar menindih tepi atas kartu pemain 2 / 4 · *diperbaiki v1.6 (diperbesar ke atas saja)*
- [x] **BUG-7** Ketukan jawaban meleset sekitar 0,35 detik saat kartu soal meluncur masuk (area klik tidak ikut bergeser) · *diperbaiki v1.6*

> **Status 30 November 2026 (v1.6):** kelima temuan uji ulang v1.5 sudah diperbaiki dan diuji ulang. Kasus tepi tim
> (`kasus_v15.py`) kini **23/23** di PC dan Android. Laporan: [`uji-v1.6/README.md`](uji-v1.6/README.md).
> Yang masih terbuka: AND-4 (coba sekali di HP sungguhan) dan SOAL-1 (opsional).

Optimalisasi & uji menyeluruh v1.7 ([detail](uji-v1.7/README.md)):

- [x] **KIN-1** Game terasa "slow motion" di HP Android · *diperbaiki v1.7: layar logis 1280×720 diperbesar SDL (`SCALED`), target 30 FPS, batas `dt` 0,25 detik, panel/bohlam/rumus disimpan sebagai sprite. Layar permainan Android ±7× lebih cepat digambar. Tinggal dicoba di HP sungguhan*
- [x] **BUG-8** F11 / Alt+Enter crash di mode `SCALED` (`That operation is not supported`) · *ditemukan `fuzz_ui` dan diperbaiki v1.7*
- [x] **BUG-9** Riwayat menulis `naik tangga 19→35` tetapi font tidak punya huruf `→` (tampil kotak) · *diperbaiki v1.7: `19 ke 35`*
- [x] **ALAT-2** `fuzz_ui_v15.py` salah melapor "kanvas lepas" di v1.7 karena kanvas Android kini layar itu sendiri · *skrip diperbarui: [`uji-v1.7/skrip/fuzz_ui_v17.py`](uji-v1.7/skrip/fuzz_ui_v17.py)*
- [x] **ALAT-3** `alat/uji_memori.py` selalu mencatat 0,0 MB · *diperbaiki v1.7 (`K32GetProcessMemoryInfo`)*

> **Status 30 November 2026 (v1.7):** semua uji lulus (11.000 permainan, 12.000 permainan fuzz logika, 25/25 uji
> antarmuka di 4 layar, fuzz UI 6 ukuran layar, uji memori 60 permainan). Semua 900 soal diperiksa: tidak ada kunci
> yang salah. Masih terbuka: AND-4 dan KIN-1 (coba di HP sungguhan) serta SOAL-1 (opsional).

Revisi aturan ular v1.8 ([detail](uji-v1.8/README.md)):

- [x] **UI-1** Baris status kartu soal ular terlalu panjang dan terpotong · *diperbaiki v1.8: "SOAL ULAR · Sejarah Indonesia · salah = turun ke 16"*
- [x] **ALAT-4** `main_sentuh_v15.py` melapor "ketuk KOCOK tidak bereaksi" setelah soal ular benar · *bukan bug (soal ular benar memang tidak membuka dadu); skrip diperbarui: [`uji-v1.8/skrip/main_sentuh_v18.py`](uji-v1.8/skrip/main_sentuh_v18.py)*
- [x] **ALAT-5** `fuzz_logika.py` memakai wasit aturan lama (ular langsung turun) · *skrip diperbarui: [`uji-v1.8/skrip/fuzz_logika_v18.py`](uji-v1.8/skrip/fuzz_logika_v18.py)*

> **Status 2 Desember 2026 (v1.8):** semua uji lulus dengan aturan soal ular (72/72 uji logika, 11.000 permainan,
> 12.000 permainan fuzz logika, 25/25 uji antarmuka di 4 layar). Masih terbuka: AND-4 dan KIN-1 (coba di HP
> sungguhan) serta SOAL-1 (opsional).

Cek versi terbaru otomatis v1.9 ([detail](uji-v1.9/README.md)):

- [x] **UPD-1** Tombol UNDUH di pop-up versi baru menimpa posisi tombol MULAI; ketukan MULAI tepat saat pop-up muncul bisa membuka browser · *diperbaiki v1.9: ketukan 0,6 detik pertama setelah pop-up muncul diabaikan*

---

## Status perbaikan v1.5

Diperbaiki 30 November 2026. Setiap butir punya pemeriksaan otomatis di
[`alat/uji_antarmuka.py`](../../../alat/uji_antarmuka.py) (16 pemeriksaan, lulus di PC dan emulasi Android 2400×1080).

| Kode | Perbaikan | File |
| --- | --- | --- |
| BUG-1 | Nama kembar ditandai di kolom yang **bisa diketik**. Kolom bot yang terkunci tidak pernah diberi error. | `main.py` `__validasi_nama()` |
| BUG-2 | Teks di kolom tidak pernah keluar batas. Saat mengetik, yang terlihat bagian akhirnya (seperti kolom isian biasa); saat tidak fokus, dipotong dengan "…". | `tampilan.py` `KolomTeks.gambar()` |
| BUG-3 | Batas 20 huruf dipotong **setelah** teks ditambahkan: `(teks + masukan)[:20]`, sehingga tempelan dan keyboard prediktif ikut dibatasi. Tab dan baris baru dibuang. | `tampilan.py` `KolomTeks.handle()` |
| BUG-4 | Huruf yang tidak ada di font (emoji, aksara lain) dibuang saat diketik, memakai `Font.metrics()`. Validasi juga menolak nama berisi huruf tak didukung. Huruf beraksen (`ñ`, `Ä`, `Ö`) tetap diterima. | `kanvas.py` `HurufSkala.punya_huruf()`, `main.py` `__saring_huruf()` |
| BUG-5 | Nama di tabel peringkat dan papan skor dipotong dengan "…" agar tidak menabrak kolom PETAK. | `tampilan.py` `potong_teks()`, `main.py` |
| AND-1 | Back (dan Esc) di Menu Utama memunculkan dialog "TUTUP APLIKASI?" (BATAL / YA, KELUAR). | `main.py` `__tombol_keyboard()` |
| AND-2 | Area sentuh dibuat lebih besar dari gambarnya: tombol SUARA +24×20 px, tombol jawaban mengisi celah antartombol. **Sebagian:** 48 dp penuh tidak muat di tata letak 1280×720 tanpa mengubah desain layar. | `main.py` `__klik_game()` |
| AND-3 | `set_text_input_rect` sekarang menerima rect dalam piksel layar (`x × skala + geser`). | `main.py` `__ke_layar_fisik()` |
| AND-4 | Event `APP_WILLENTERBACKGROUND` / `APP_DIDENTERFOREGROUND` ditangani: waktu soal berhenti saat diminimalkan, dan kanvas dipasang ulang ke permukaan layar baru saat dibuka lagi. **Tetap perlu dicoba di HP sungguhan.** | `main.py` `__pulihkan_layar()` |

### Sebelum dan sesudah

| Sebelum (v1.4) | Sesudah (v1.5) |
| --- | --- |
| ![Bot 1 sebelum](gambar/setup_bot1.png) | ![Bot 1 sesudah: error di kolom pemain 1](gambar/sesudah_setup_bot1.png) |
| ![Nama panjang sebelum](gambar/setup_panjang.png) | ![Nama panjang sesudah: terpotong rapi](gambar/sesudah_setup_panjang.png) |
| ![Emoji sebelum](gambar/game_nama.png) | ![Emoji sesudah: dibuang, nama menjadi Budi](gambar/sesudah_game_nama.png) |
| ![Peringkat sebelum](gambar/menang_nama.png) | ![Peringkat sesudah: nama dipotong dengan …](gambar/sesudah_menang_nama.png) |
| Back di Menu: tidak terjadi apa-apa | ![Back di Menu sesudah: dialog tutup aplikasi](gambar/sesudah_back_menu.png) |

Gambar "sesudah" dibuat dengan [`skrip/tangkap_sesudah.py`](skrip/tangkap_sesudah.py).

### Uji ulang setelah perbaikan

| Uji | Hasil |
| --- | --- |
| `alat/uji_antarmuka.py` (PC dan emulasi Android 2400×1080) | 16/16 lulus di masing-masing |
| `alat/uji_logika.py` | 65/65 lulus |
| `alat/uji_massal.py 3600` | 3.960 permainan, 0 pelanggaran |
| `skrip/fuzz_ui.py` PC, 2400×1080, 800×480 | 3 × 10.000 frame, tanpa crash |
| `skrip/fuzz_logika.py 7` | 3.000 permainan, 0 pelanggaran |
| `skrip/main_sentuh.py 800x480` | Semua ronde selesai |

Catatan: `skrip/kasus.py` ditulis untuk perilaku v1.4. Di v1.5, kasus 1 (Back di Menu) kini membuka dialog, sehingga
langkah berikutnya di skrip itu ikut tertahan dialog. Kasus yang sama kini diperiksa oleh `alat/uji_antarmuka.py`.

---

## Detail bug

### BUG-1 · Nama "Bot 1" membuat pemain macet di mode VS BOT

| | |
| --- | --- |
| Lokasi | `main.py` → `App.__validasi_nama()` |
| Platform | PC & Android |
| Dampak | Sedang. Pemain tidak tahu harus memperbaiki kolom yang mana. |

**Langkah:** Mulai → VS BOT → isi nama pemain 1 dengan `Bot 1` → MULAI MAIN.
**Hasil:** Permainan tidak dimulai. Error "Nama sudah dipakai" ditandai di kolom **pemain 2 (bot)**,
padahal kolom itu terkunci (`bisa_diubah = False`). Kolom pemain 1 tidak ditandai.
**Harapan:** Error ditandai di kolom yang bisa diedit (pemain 1), atau nama bot dibuat unik otomatis.
Log: [`log/08_kasus_tepi_pc.txt`](log/08_kasus_tepi_pc.txt) baris 2.

![Nama Bot 1 di mode vs bot](gambar/setup_bot1.png)

**Saran perbaikan:** Saat ada nama kembar, beri error pada kolom yang `bisa_diubah`, bukan selalu kolom kedua.

### BUG-2 · Nama panjang meluber keluar kolom

| | |
| --- | --- |
| Lokasi | `tampilan.py` → `KolomTeks.gambar()` |
| Dampak | Rendah (visual) |

`KolomTeks.MAKS_KETIK = 20`, tetapi kolom hanya selebar 320 px. Huruf lebar seperti "W" sudah keluar
kolom sebelum 20 karakter. Teks lalu bertumpuk dengan pesan error "Maksimal 12 karakter".

![Nama panjang meluber](gambar/setup_panjang.png)

**Saran perbaikan:** Potong tampilan teks dengan `clip` selebar kolom, atau geser teks ke kiri seperti kolom isian biasa.

### BUG-3 · Teks tempelan melewati batas 20 karakter

| | |
| --- | --- |
| Lokasi | `tampilan.py` → `KolomTeks.handle()` |
| Dampak | Rendah. Validasi tetap menolak nama di atas 12 karakter. |

`handle()` hanya memeriksa `len(self.teks) < MAKS_KETIK` **sebelum** menambahkan `event.text`.
Satu event `TEXTINPUT` bisa berisi banyak huruf (paste, IME, keyboard prediktif Android),
sehingga 50 huruf masuk sekaligus. Log: `log/08_kasus_tepi_*.txt` baris 3.

**Saran perbaikan:** `self.teks = (self.teks + event.text)[:self.MAKS_KETIK]`

### BUG-4 · Emoji di nama tampil sebagai kotak kosong

| | |
| --- | --- |
| Lokasi | `tampilan.py` → `KolomTeks.handle()` dan validasi nama di `main.py` |
| Dampak | Rendah–sedang di Android, karena emoji sangat mudah terketik dari keyboard HP |

Nama `😀👍` diterima dan permainan dimulai, tetapi font Atkinson Hyperlegible tidak punya glyph emoji.
Akibatnya nama tampil sebagai □□ di papan skor dan tabel peringkat.

![Emoji di papan skor](gambar/game_nama.png)

**Saran perbaikan:** Tolak karakter yang tidak ada di font. Pygame 2.1 sudah punya `Font.metrics(ch)`,
yang mengembalikan `None` untuk karakter tanpa glyph.

### BUG-5 · Nama 12 huruf lebar hampir menabrak kolom PETAK

| | |
| --- | --- |
| Lokasi | `main.py` → `App.__gambar_pemenang()` |
| Dampak | Sangat rendah (visual, masih terbaca) |

"WWWWWWWWWWWW" berakhir sekitar x = 718, sedangkan angka PETAK berada di x ≈ 740.
Huruf beraksen (`ñandú-ÄÖ`) tampil benar.

![Peringkat dengan nama lebar](gambar/menang_nama.png)

**Saran perbaikan:** Potong nama dengan "…" seperti di papan skor (`__gambar_skor` sudah melakukannya).

---

## Catatan khusus Android

### AND-1 · Tombol Back di Menu Utama tidak bereaksi

`App.__tombol_keyboard()` menangani `K_AC_BACK` di layar Game, Setup, Cara Bermain, dan Pemenang,
tetapi **tidak di Menu**. Pengguna Android biasanya keluar dengan Back, jadi aplikasi terasa "macet".
Log: `log/08_kasus_tepi_android.txt` baris 1 (`Back di menu -> menu konfirmasi False berjalan True`).
**Saran:** Di menu, Back memunculkan dialog "TUTUP APLIKASI?". Dialog ini sudah ada di `__gambar_konfirmasi`.

### AND-2 · Target sentuh kecil

Diukur dengan `skrip/tangkap_android.py`. Ukuran dp memakai asumsi kepadatan HP 2400×1080 sekitar 2,625 (≈ 420 dpi).

| Tombol | 2400×1080 (px fisik) | ≈ dp | 800×480 (px fisik) |
| --- | --- | --- | --- |
| SUARA: NYALA/MATI | 225 × **36** | **~14 dp** | 94 × **15** |
| Jawaban A–D | 392 × 69 | ~26 dp | 163 × 29 |
| KOCOK DADU | 726 × 84 | ~32 dp | 302 × 35 |
| Jumlah pemain (2/3/4) | 96 × 66 | ~25 dp | 40 × 28 |

Pedoman Android merekomendasikan minimal **48 dp**. Tombol SUARA paling sulit diketuk.

![Tampilan Android 2400x1080](gambar/android_2400.png)

### AND-3 · Posisi panel keyboard tidak sesuai skala

`App.__fokus_kolom()` memanggil `pygame.key.set_text_input_rect(kolom.rect)` dengan koordinat logis 1280×720.
Di Android, layar sebenarnya diskalakan (`self.skala`) dan digeser (`self.geser`), sehingga sistem
mendapat posisi kolom yang salah dan keyboard bisa menutupi kolom nama.
**Saran:** Kirim rect fisik, yaitu `x * skala + geser[0]`, `y * skala + geser[1]`, `w * skala`, `h * skala`.

### AND-4 · Perlu diuji di HP sungguhan: keluar-masuk aplikasi

Event `APP_WILLENTERBACKGROUND` / `APP_DIDENTERFOREGROUND` tidak ditangani, dan kanvas Android digambar ke
`subsurface` dari permukaan layar yang dibuat saat start. Bila SDL membuat ulang permukaan layar setelah
aplikasi dibuka lagi, layar bisa hitam atau tidak ter-update. **Ini tidak bisa diuji di emulasi**, jadi perlu
dicoba manual: buka game → tekan Home → buka lagi → lanjutkan main.

---

## Catatan kualitas soal

### SOAL-1 · Kunci jawaban sering pilihan terpanjang (opsional)

| Mapel | Kunci = pilihan terpanjang | Wajarnya |
| --- | --- | --- |
| Penjas Orkes | 128/300 (**43%**) | ~25% |
| Sejarah Indonesia | 123/300 (**41%**) | ~25% |
| Matematika | 49/300 (16%) | ~25% |

Siswa bisa menebak dari panjang teks. Bukan bug, tetapi bisa dipertimbangkan saat merevisi soal.

---

## Daftar lengkap simulasi

Total **17.264 permainan penuh** dijalankan, ditambah **400.000 frame** fuzz antarmuka.
Semua skrip memakai seed tetap, sehingga hasilnya bisa diulang persis.

| # | Simulasi | Jumlah dijalankan | Hasil | Log |
| --- | --- | --- | --- | --- |
| 1 | Uji logika bawaan (`alat/uji_logika.py`) | 66 kasus × 3 kali | Semua lulus | [01](log/01_uji_logika_bawaan.txt) |
| 2 | Uji massal bawaan (`alat/uji_massal.py 1000`, seed 2026) | 1.100 permainan × 2 kali = **2.200** | 0 pelanggaran | [03](log/03_uji_massal_bawaan_1000.txt), [ringkasan](log/03_uji_massal_HASIL_UJI_1000.md) |
| 3 | Audit `soal.json` | 900 soal | Bersih (lihat SOAL-1) | [04](log/04_audit_data_soal.txt) |
| 4 | Verifikasi kunci Matematika (sympy) | 300 soal | 300/300 benar* | [05](log/05_verifikasi_matematika.txt) |
| 5 | Fuzz logika: aksi acak ke `GameManager` | 5 putaran × 3.000 = **15.000** permainan | 0 pelanggaran | [06 seed 7](log/06_fuzz_logika_seed7.txt), [06 seed 99](log/06_fuzz_logika_seed99.txt) |
| 6 | Fuzz UI: klik/sentuh, tombol, teks, gulir, QUIT, Back acak | 20 putaran × 20.000 = **400.000 frame** | Tanpa crash | [07_*](log/) |
| 7 | Kasus tepi terarah (11 kasus) | 4 putaran (PC & Android) | 5 temuan → BUG-1..4, AND-1 | [08 PC](log/08_kasus_tepi_pc.txt), [08 Android](log/08_kasus_tepi_android.txt) |
| 8 | Pemain sungguhan lewat ketukan layar sampai menang | 8 ronde × 8 putaran = **64** permainan | Semua selesai | [09_*](log/) |
| 9 | Tangkapan layar nama aneh & Android | 7 gambar | BUG-2, 4, 5, AND-2 | [gambar/](gambar/) |

\* 290 soal dicek otomatis. 10 soal "Rumus modal akhirnya" berbentuk rumus dan dicek manual: semua kunci
`M(1 + i)^{n}` benar.

### Rincian per simulasi

**#5 Fuzz logika.** Setiap langkah memilih aksi acak (`jawab` benar/salah/aneh `"a"`, `"E"`, `""`, `1`, `None`;
`kurangi_waktu` 0,01/5/31/-1 detik; `lanjut_setelah_hasil`; `kocok_dadu`; `selesai_animasi`), **termasuk di state
yang salah**, untuk meniru klik ganda dan klik di saat yang tidak tepat. Yang diperiksa:
konfigurasi papan (tangga/ular tidak bertumpuk atau berantai, tidak di petak 1/64), tingkat soal = kesulitan papan,
posisi = perhitungan wasit (dadu + pantulan + tangga/ular), skor (+10 benar, +5 tangga, tidak pernah negatif),
urutan giliran, tepat satu pemenang di petak 64, peringkat pertama = pemenang, state tidak berubah setelah SELESAI,
dan `reset()` bersih. Variasi: 3 kesulitan × 4 kategori × 2–4 pemain × campuran manusia/bot.
Catatan: di putaran pertama 7 permainan tercatat "tidak selesai". Ternyata batas 20.000 aksi acak terlalu kecil;
setelah batas dinaikkan, semuanya selesai. **Bukan bug.**

**#6 Fuzz UI.** 80% klik diarahkan ke tombol yang ada (±3 px) dan 20% ke titik acak (termasuk di luar layar).
Juga dikirim klik kanan dan scroll-button, tombol A–D/1–4/Spasi/Enter/Esc/Back/Tab/Backspace/M/F11/Alt+Enter,
teks (`Budi`, spasi, emoji, `ÄÖÜ`, 30 huruf, aksara Jepang, tab), mouse wheel, dan QUIT.
`handle_event`, `update`, `render`, dan `__tampilkan` dipanggil langsung sehingga exception tidak tertelan oleh `try/except` di `run()`.

| Lingkungan | Resolusi | Hasil |
| --- | --- | --- |
| Python 3.13 + pygame 2.6.1 | PC, 2400×1080, 1280×800, 800×480, 1080×2400 | Tanpa crash |
| Python 3.10 + pygame 2.1.0 (setara APK) | PC, 2400×1080, 1280×800, 800×480, 1080×2400 | Tanpa crash |

Android diemulasikan dengan `ANDROID_ARGUMENT=1` (membuat `IS_ANDROID = True`) dan ukuran layar HP palsu.
Jalur yang dipakai sama dengan APK: layar penuh, skala, bilah gelap, dan subsurface.

**#7 Kasus tepi.**

| No | Kasus | Hasil | Status |
| --- | --- | --- | --- |
| 1 | Back di Menu Utama | Tidak terjadi apa-apa | AND-1 |
| 2 | Pemain 1 = "Bot 1" di VS BOT | Error di kolom bot terkunci | BUG-1 |
| 3 | Tempel 50 huruf | 50 huruf masuk (batas 20) | BUG-3 |
| 4 | Ganti jumlah pemain saat kolom 4 fokus, lalu mengetik | Fokus dilepas, teks tidak bocor | OK |
| 5 | Nama emoji | Diterima, tampil □□ | BUG-4 |
| 6 | Waktu soal saat dialog konfirmasi terbuka | Berhenti (30 → 30) | OK |
| 7 | Ketuk jawaban saat dialog terbuka | Diabaikan | OK |
| 8 | QUIT (tutup jendela) saat bermain | Muncul konfirmasi dulu | OK |
| 10 | Gulir riwayat | Tidak minus / berlebih | OK |
| 11 | Waktu habis | Dianggap salah, jawaban kosong | OK |
| 12 | Rect keyboard di Android | Masih koordinat logis | AND-3 |

**#8 Pemain sungguhan.** Ketukan dikirim ke **piksel layar fisik** (memperhitungkan skala dan bilah gelap) di
PC, 2400×1080, 1600×720, dan 800×480 dengan Python 3.10 + pygame 2.1.0. Setiap ronde berjalan seperti ini:
pilih mode → jumlah → kesulitan → kategori → ketik nama → MULAI MAIN → menjawab (60% benar) → KOCOK DADU →
sampai menang → MAIN LAGI / MENU UTAMA. Sesekali ditekan Back lalu BATAL, dan Back lalu YA, KELUAR.
Setiap ketukan jawaban dicek: huruf yang tercatat harus sama dengan tombol yang diketuk.
Hasilnya, 8 ronde × 4 resolusi selesai, ditambah 2 putaran ulang. Catatan: pesan "ketuk KOCOK tidak bereaksi" di
putaran awal adalah **artefak tes** (render dilewati, padahal status tombol diperbarui saat render).
Di game asli, render berjalan setiap frame. **Bukan bug.**

### Yang sudah diperiksa dan tidak bermasalah

- Sintaks kode kompatibel dengan Python 3.10 (versi APK), diperiksa dengan `vermin`
- Tidak ada ID/pertanyaan soal duplikat, tidak ada pilihan kembar, kurung seimbang, semua karakter ada di font
- Sebaran kunci A/B/C/D tepat 25 per mapel per tingkat
- Tidak ada soal yang terpotong (lebih dari 3 baris) atau menimpa tombol jawaban, dan tidak ada jawaban yang melebihi 2 baris
- Tangga/ular tidak berantai (ujung tangga tidak jatuh di kepala ular, dan sebaliknya)
- Dadu adil (sekitar 16,7% per angka, lihat log #2)
- Akurasi bot sesuai target: Mudah 45,8% / Sedang 64,8% / Sulit 85,0% (target 45/65/85)

---

## Cara menjalankan ulang

Jalankan dari folder utama repo. Gunakan driver dummy agar tidak butuh layar:

```bash
export SDL_VIDEODRIVER=dummy SDL_AUDIODRIVER=dummy     # Windows (PowerShell): $env:SDL_VIDEODRIVER="dummy"
pip install pygame sympy

python "docs/To Do/Bug report/skrip/audit_data.py"
python "docs/To Do/Bug report/skrip/cek_mtk.py"
python "docs/To Do/Bug report/skrip/fuzz_logika.py" 7
python "docs/To Do/Bug report/skrip/fuzz_ui.py" pc 3 20000
python "docs/To Do/Bug report/skrip/fuzz_ui.py" 2400x1080 3 20000     # emulasi Android
python "docs/To Do/Bug report/skrip/kasus.py"                          # PC
python "docs/To Do/Bug report/skrip/kasus.py" android                  # emulasi Android
python "docs/To Do/Bug report/skrip/main_sentuh.py" 800x480 8
python "docs/To Do/Bug report/skrip/tangkap_android.py" 2400x1080 layar.png
```

Untuk meniru lingkungan APK, pakai Python 3.10 + `pygame==2.1.0`.
