# Perbaikan & Uji Ulang v1.6

| | |
| --- | --- |
| **Hari, tanggal** | Senin, 30 November 2026 |
| **Versi game** | **1.6** |
| **Menindaklanjuti** | 5 temuan baru di [laporan uji v1.5](../uji-v1.5/README.md#temuan-baru) |
| **Hasil** | **5/5 temuan diperbaiki**, semua uji ulang lulus, 0 crash, 0 kesalahan logika |

## Perbaikan

| Kode | Masalah (dari laporan v1.5) | Perbaikan v1.6 | File |
| --- | --- | --- | --- |
| AND-4b | Penanganan keluar-masuk aplikasi tidak aktif di APK karena pygame 2.1.0 tidak punya `pygame.APP_WILLENTERBACKGROUND` | Pakai nomor event SDL sebagai cadangan: `0x103`/`0x104` (masuk latar) dan `0x106` (kembali), lewat konstanta `APP_KE_LATAR` / `APP_KE_DEPAN` | `main.py` |
| BUG-4b | `❤️ ☺ ✌ ⭐`, huruf Kiril, Han, Arab lolos dan tampil □, karena SDL_ttf mengembalikan ukuran glyph pengganti, bukan `None` | `punya_huruf()` membandingkan karakter dengan glyph pengganti (U+FFFF): bila **ukuran dan gambarnya sama**, huruf dianggap tidak ada. Hasil disimpan di cache | `kanvas.py` |
| ALAT-1 | `alat/uji_antarmuka.py` crash di pygame 2.1.0 | Uji memakai `APP_KE_LATAR` / `APP_KE_DEPAN` dari `main.py`, bukan nama konstanta pygame | `alat/uji_antarmuka.py` |
| BUG-6 | Area sentuh SUARA menindih tepi atas kartu pemain 2 / 4 | Area sentuh diperbesar ke atas dan ke samping saja (`x−12, y−14, w+24, h+14`); batas bawahnya tidak berubah | `main.py` `__klik_game()` |
| BUG-7 | Ketukan jawaban meleset ±0,35 detik saat kartu soal meluncur masuk | Area klik tombol jawaban ikut digeser dengan nilai `geser` yang sama seperti saat digambar | `main.py` `__klik_game()` |

![Sesudah: nama dengan emoji BMP, Kiril, dan Han otomatis dibersihkan](gambar/sesudah_huruf_tanpa_glyph.png)

Nama yang diketik `Ani❤️`, `☺Budi✌`, `СергейCitra`, `李华Dewi⭐` otomatis menjadi **Ani, Budi, Citra, Dewi**.
Tidak ada lagi kotak kosong di papan skor:

![Sesudah: papan skor tanpa kotak kosong](gambar/sesudah_huruf_tanpa_glyph_game.png)

## Pemeriksaan baru di `alat/uji_antarmuka.py`

Dari 16 menjadi **23 pemeriksaan**:

| Pemeriksaan baru | Untuk |
| --- | --- |
| Emoji BMP, Kiril, Han, Arab dibuang | BUG-4b |
| `é ñ Ä ß Ω €` tetap diterima | BUG-4b (tidak terlalu ketat) |
| Event mentah `0x103` dikenali sebagai masuk latar | AND-4b (cara pygame 2.1.0 di APK menerimanya) |
| Event mentah `0x106` dikenali sebagai kembali | AND-4b |
| Ketukan di tepi atas kartu pemain 2 tidak mengubah suara | BUG-6 |
| Ketukan sedikit di atas tombol SUARA tetap kena | BUG-6 (area sentuh tetap besar) |
| Ketukan di sisi kanan tombol B yang sedang bergeser memilih B | BUG-7 |

Pemeriksaan AND-2 lama ("ketukan 8 px di **bawah** SUARA") diganti menjadi "8 px di **kiri** SUARA", karena area di bawah
tombol memang sengaja tidak lagi dihitung (BUG-6).

## Hasil uji ulang

Semua log ada di [`log/`](log/).

| Uji | Hasil |
| --- | --- |
| `alat/uji_logika.py` | Semua lulus |
| `alat/uji_antarmuka.py` · PC, 2400×1080, 800×480, 1600×720 | **23/23** di keempat layar |
| `uji-v1.5/skrip/kasus_v15.py` (kasus tepi tim) · PC, 2400×1080, 800×480 | **23/23** di ketiganya (v1.5: 17/23) |
| `uji-v1.5/skrip/fuzz_ui_v15.py` seed 21 · PC, 2400×1080, 800×480 | 3 × 20.000 frame tanpa crash, ±146 kali keluar-masuk aplikasi, kanvas tidak pernah lepas |
| `skrip/fuzz_logika.py` seed 11 | 3.000 permainan, 0 pelanggaran |
| `uji-v1.5/skrip/main_sentuh_v15.py` 2400×1080 | Semua ronde selesai |
| `alat/uji_massal.py 3600` | 3.960 permainan, 0 pelanggaran |
| `uji-v1.5/skrip/cek_font.py` | Karakter tanpa glyph (mis. `й`, `❤`) kini `punya_huruf=False` |

Catatan: uji di atas dijalankan dengan Python 3.12 + pygame 2.6.1. Untuk pygame 2.1.0 (setara APK), AND-4b diuji dengan
mengirim event bernomor mentah `0x103` / `0x106`, yaitu bentuk event yang diterima pygame 2.1.0. APK v1.6 juga dipasang
dan dijalankan otomatis di emulator Android 13 oleh GitHub Actions.

## Masih terbuka

| Kode | Status |
| --- | --- |
| AND-4 | Penanganan sudah aktif di APK (AND-4b). Tetap perlu dicoba sekali di HP sungguhan: buka game → Home → buka lagi → lanjut main |
| SOAL-1 (opsional) | Belum dikerjakan. 205 soal Penjas & Sejarah kuncinya satu-satunya pilihan terpanjang; perlu menulis ulang pengecoh satu per satu |
