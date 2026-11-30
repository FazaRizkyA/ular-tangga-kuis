# Laporan Uji v1.5 — 28.248 Simulasi (PC & Android)

| | |
| --- | --- |
| **Hari, tanggal** | Senin, 30 November 2026 |
| **Jam** | 11.23 – 11.37 WIB (04.23 – 04.37 UTC), simulasi berjalan sekitar 14 menit di 4 CPU |
| **Versi game** | **1.5** (commit `7233fa1` di `main`) |
| **Lingkungan** | **A:** Python 3.13 + pygame 2.6.1 (SDL 2.28.4, **SDL_ttf 2.20.1**) · **B (setara APK):** Python 3.10 + **pygame 2.1.0** |
| **Android** | Diemulasikan (`IS_ANDROID = True`) di 2400×1080, 1600×720, 1280×800, 800×480, 1080×2400 |
| **Total** | **28.248 permainan penuh + 400.000 frame UI** (2.891 kali keluar-masuk aplikasi) |
| **Hasil** | **0 crash, 0 kesalahan logika**, 5 temuan baru (BUG-4b, AND-4b, ALAT-1, BUG-6, BUG-7) |

Mengapa ada lingkungan B? `buildozer.spec` memakai python-for-android `v2023.09.16`. Resep di tag itu membangun APK dengan
**pygame 2.1.0**, SDL 2.26.1, dan SDL_ttf 2.20.1. Perilaku pygame di APK paling dekat ditiru oleh lingkungan B,
sedangkan ukuran huruf (SDL_ttf) paling dekat ditiru oleh lingkungan A.

---

## Ringkasan hasil

| # | Simulasi | Jumlah | Hasil | Log |
| --- | --- | --- | --- | --- |
| 1 | Uji logika bawaan `alat/uji_logika.py` | 66 pemeriksaan × 2 lingkungan | A: 66/66 · B: 65/66 (lihat catatan 1) | [01](log/) |
| 2 | Uji antarmuka bawaan v1.5 `alat/uji_antarmuka.py` | 16 pemeriksaan × 4 layar × 2 lingkungan | A: 16/16 di semua layar · B: **crash** di pemeriksaan ke-14 (ALAT-1) | [02](log/) |
| 3 | Uji massal bawaan `alat/uji_massal.py` (wasit independen) | A: **11.000** · B: **2.200** permainan | 0 pelanggaran | [03 A](log/03_uji_massal_py313_10000.txt), [03 B](log/03_uji_massal_py310_2000.txt) |
| 4 | Fuzz logika: aksi acak ke `GameManager`, termasuk di state yang salah | 5 seed × 3.000 = **15.000** permainan | 0 pelanggaran | [04](log/) |
| 5 | Fuzz antarmuka v1.5: klik, sentuh, tombol, teks aneh, Back, keluar-masuk aplikasi | 20 putaran × 20.000 = **400.000 frame** | Tanpa crash, kanvas tidak pernah lepas dari layar | [05](log/) |
| 6 | Pemain simulasi mengetuk layar sampai menang, lalu Main Lagi / Menu / Back | 6 kombinasi × 8 = **48** permainan (361.524 frame) | 48/48 selesai | [06](log/) |
| 7 | Kasus tepi v1.5 (perbaikan BUG-1..5, AND-1..4) | 23 kasus × 3 layar × 2 lingkungan | A: 17/23 · B: 16/23 → temuan di bawah | [07](log/) |
| 8 | Audit isi `soal.json` | 900 soal | Bersih | [08](log/08_audit_soal.txt) |
| 9 | Verifikasi ulang kunci Matematika (sympy) | 300 soal | 300/300 benar | [09](log/09_verifikasi_matematika.txt) |

**Total permainan penuh:** 11.000 + 2.200 + 15.000 + 48 = **28.248**.

### Statistik uji massal 11.000 permainan (lingkungan A, seed 2026, 202 detik)

| | Mudah | Sedang | Sulit |
| --- | --- | --- | --- |
| Permainan selesai | 3.669 | 3.670 | 3.661 |
| Rata-rata putaran sampai ada pemenang | 28,2 | 32,1 | 58,6 |
| Putaran terpanjang | 112 | 250 | 484 |
| Soal dijawab | 296.295 | 336.303 | 602.793 |
| Bot menjawab benar (target) | 45,2% (45%) | 65,1% (65%) | 85,0% (85%) |
| Kena tangga / ular per 100 langkah | 10,5 / 7,2 | 8,4 / 10,5 | 4,5 / 16,0 |
| Mode vs Bot dimenangi bot | 53,0% | 71,0% | 75,9% |

Dadu adil: tiap angka 16,60–16,73% dari **726.754 lemparan** (teori 16,67%).

---

## Status perbaikan v1.5 (diuji ulang)

| Kode | Perbaikan | Hasil uji ulang |
| --- | --- | --- |
| BUG-1 | Nama kembar ditandai di kolom yang bisa diketik | ✅ Lulus, termasuk variasi 3 pemain (`bot 2`) dan 4 pemain (`Ali`/`ali`/`ALI`) |
| BUG-2 | Teks kolom tidak keluar kolom | ✅ Lulus |
| BUG-3 | Batas 20 karakter, karakter kontrol dibuang | ✅ Lulus (tempel 50 huruf → 20; `Enter`/`Tab`/`NUL` dibuang) |
| BUG-4 | Emoji dibuang dari nama | ⚠️ **Sebagian.** 😀 👍🏽 dibuang, tetapi `❤️ ☺ ✌ ⭐`, huruf Kiril, dan huruf Han lolos → **BUG-4b** |
| BUG-5 | Nama dipotong "…" di tabel peringkat | ✅ Lulus |
| AND-1 | Back di menu membuka dialog tutup aplikasi | ✅ Lulus (Back lagi menutup dialog; YA, KELUAR dan QUIT menutup aplikasi) |
| AND-2 | Area sentuh SUARA & jawaban diperbesar | ✅ Lebih mudah diketuk, tetapi area SUARA menindih kartu pemain 2 → **BUG-6** |
| AND-3 | Rect keyboard dalam piksel layar | ✅ Lulus |
| AND-4 | Waktu & animasi berhenti saat aplikasi di latar | ✅ di pygame 2.6.1 · ❌ **tidak aktif di pygame 2.1.0 (APK)** → **AND-4b** |

---

## Temuan baru

### AND-4b · Perbaikan keluar-masuk aplikasi tidak aktif di APK

| | |
| --- | --- |
| Lokasi | `main.py` → `App.handle_event()` |
| Dampak | **Sedang.** Fitur v1.5 untuk Android tidak bekerja di APK. |

Kode v1.5:

```python
if event.type == getattr(pygame, "APP_WILLENTERBACKGROUND", -1):
```

pygame **2.1.0**, versi yang dibangun python-for-android untuk APK, **belum punya** konstanta `pygame.APP_WILLENTERBACKGROUND`
dan `APP_DIDENTERFOREGROUND`, sehingga nilainya `-1` dan event tidak pernah cocok. Event dari SDL tetap sampai ke game
dengan nomor mentah 259 (`0x103`) dan 262 (`0x106`), tetapi diabaikan. Log [`cek_latar`](skrip/cek_latar.py):

```
pygame 2.6.1: di_latar=True,  waktu soal 30.0 -> 30.0 setelah 5 detik di latar
pygame 2.1.0: di_latar=False, waktu soal 30.0 -> 25.0 setelah 5 detik di latar
```

Pada kasus tepi #21 (lingkungan B), animasi bidak tetap berjalan saat aplikasi di latar.
Catatan: SDL di Android biasanya membekukan loop game saat aplikasi dijeda, jadi dampak nyatanya bisa lebih kecil.
Meski begitu, kode perbaikan v1.5 tidak pernah jalan di APK.

**Saran perbaikan:** pakai nomor SDL sebagai cadangan.

```python
APP_KE_LATAR = getattr(pygame, "APP_WILLENTERBACKGROUND", 0x103)
APP_KE_DEPAN = getattr(pygame, "APP_DIDENTERFOREGROUND", 0x106)
```

### ALAT-1 · `alat/uji_antarmuka.py` crash di pygame 2.1.0

Baris 151 memanggil `pygame.event.Event(pygame.APP_WILLENTERBACKGROUND)` secara langsung →
`AttributeError: module 'pygame' has no attribute 'APP_WILLENTERBACKGROUND'`. Pemeriksaan AND-4 dan BUG-5 tidak sempat
berjalan di lingkungan yang setara APK. Log: `log/02_uji_antarmuka_py310_*.txt`.
**Saran:** pakai nomor cadangan yang sama seperti AND-4b.

### BUG-4b · Penyaring huruf hanya membuang emoji di luar BMP

| | |
| --- | --- |
| Lokasi | `kanvas.py` → `HurufSkala.punya_huruf()` |
| Dampak | Rendah–sedang. `❤️` dan `☺` termasuk yang paling sering dipakai di keyboard HP. |

`punya_huruf()` menganggap karakter tidak ada bila `Font.metrics(ch)[0] is None`. Ternyata untuk karakter yang tidak ada
di font tetapi berada di BMP (U+0000–U+FFFF), SDL_ttf mengembalikan **ukuran glyph pengganti `.notdef`**, bukan `None`.
Semua karakter berikut mengembalikan metrics yang sama persis, `(1, 11, 0, 16, 12)`, dan lolos penyaring:

| Karakter | Hasil |
| --- | --- |
| `❤` U+2764 (bagian dari ❤️), `☺` `✌` `⭐` `☃` | Lolos, tampil □ |
| `Сергей` (Kiril), `李华` (Han), `ض` (Arab) | Lolos, tampil □ |
| `😀` `👍🏽` (di luar BMP) | ✅ dibuang |
| `é` `ñ` `Ä` `ß` `Ω` `€` | ✅ diterima, tampil benar |

![Huruf tanpa glyph tampil sebagai kotak](gambar/huruf_tanpa_glyph.png)

Hasilnya sama di pygame 2.6.1 dan 2.1.0. Log: [`cek_font`](skrip/cek_font.py), `log/07_kasus_v15_*`.

**Saran perbaikan:** bandingkan dengan metrics glyph pengganti, misalnya

```python
self.__notdef = self.f.metrics("￿")[0]          # karakter yang pasti tidak ada di font
...
m = self.f.metrics(ch)[0]
return m is not None and (m != self.__notdef or ch == " ")
```

atau bandingkan hasil `render(ch)` dengan `render("￿")`.

### BUG-6 · Area sentuh SUARA menindih kartu pemain 2

| | |
| --- | --- |
| Lokasi | `main.py` → `App.__klik_game()` (`self.t_suara.inflate(24, 20)`) |
| Dampak | Rendah |

Area sentuh SUARA setelah diperbesar adalah `Rect(1082, 19, 174, 44)`, yaitu y = 19–63, sedangkan kartu pemain 2 mulai
y = 58 (55 saat sedang giliran). Ketukan di tepi atas kartu pemain 2 / 4 ikut menyalakan atau mematikan suara.
**Saran:** perbesar ke atas saja, misalnya `pygame.Rect(t.x - 12, t.y - 14, t.w + 24, t.h + 18)` dengan batas bawah ≤ 54.

### BUG-7 · Ketukan jawaban meleset saat kartu soal meluncur masuk (sudah ada sejak 1.4)

| | |
| --- | --- |
| Lokasi | `main.py` → `App.__klik_game()` vs `App.__gambar_soal()` |
| Dampak | Rendah, hanya sekitar 0,35 detik pertama setiap soal |

Tombol jawaban **digambar** bergeser hingga 40 px (`rect.move(geser, 0)`) selama animasi soal masuk, tetapi **area klik**
tidak ikut bergeser. Ketukan di sisi kanan tombol B yang terlihat tidak mengenai apa pun (tercatat `None`).
**Saran:** di `__klik_game`, geser `rect` dengan nilai `geser` yang sama, atau abaikan klik sampai animasi selesai.

---

## Catatan (bukan bug)

1. **`uji_logika` gagal 1 di lingkungan B** ("soal 779 tidak muat di kartu"). Penyebabnya: wheel pygame 2.1.0 untuk PC
   membawa SDL_ttf lama dengan ukuran huruf sedikit berbeda. **APK memakai SDL_ttf 2.20.1**, sama dengan lingkungan A,
   dan di sana soal 779 muat. Bukan bug di APK.
2. **Risiko layar hitam setelah keluar-masuk aplikasi (AND-4 lama) ternyata kecil.** Dalam 2.891 kali keluar-masuk
   (separuhnya disertai pembuatan ulang permukaan layar), kanvas **tidak pernah** lepas dari permukaan layar aktif,
   baik di pygame 2.6.1 maupun 2.1.0. Pygame memakai ulang objek permukaan layar yang sama. Tetap disarankan dicoba di HP.
3. `fuzz_ui` mencatat `permainan_selesai=0`. Ini wajar karena klik acak sering keluar ke menu. Permainan sampai selesai
   diuji oleh simulasi #3, #4, dan #6.

---

## Isi folder

| Path | Isi |
| --- | --- |
| [`log/`](log/) | 55 file keluaran mentah. `00_waktu.txt` = jam mulai/selesai, `00_jadwal.txt` = jadwal tiap tugas |
| [`gambar/`](gambar/) | Bukti BUG-4b |
| [`skrip/jalankan_semua.sh`](skrip/jalankan_semua.sh) | Menjalankan ulang semuanya |
| [`skrip/fuzz_ui_v15.py`](skrip/fuzz_ui_v15.py) | Fuzz UI + event keluar-masuk aplikasi + teks aneh |
| [`skrip/kasus_v15.py`](skrip/kasus_v15.py) | 23 kasus tepi perbaikan v1.5 |
| [`skrip/main_sentuh_v15.py`](skrip/main_sentuh_v15.py) | Pemain simulasi lewat ketukan layar |
| [`skrip/cek_font.py`](skrip/cek_font.py) · [`skrip/cek_latar.py`](skrip/cek_latar.py) | Bukti BUG-4b dan AND-4b |

Skrip uji 1.4 (`fuzz_logika.py`, `audit_data.py`, `cek_mtk.py`) dipakai ulang dari [`../skrip/`](../skrip/).

### Cara menjalankan ulang

```bash
pip install pygame sympy
# opsional, lingkungan setara APK:
python3.10 -m venv venv310 && venv310/bin/pip install pygame==2.1.0
PY310=venv310/bin/python bash "docs/To Do/Bug report/uji-v1.5/skrip/jalankan_semua.sh"
```

Hasil baru ditulis ke `docs/To Do/Bug report/uji-v1.5/log-ulang/`. `docs/HASIL_UJI.md` dicadangkan dan dikembalikan otomatis.
