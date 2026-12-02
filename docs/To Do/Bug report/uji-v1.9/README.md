# Cek Versi Terbaru Otomatis & Uji v1.9

| | |
| --- | --- |
| **Hari, tanggal** | Rabu, 2 Desember 2026 |
| **Versi game** | **1.9** |
| **Fitur baru** | Bila terhubung internet, aplikasi mengecek versi rilis terbaru di GitHub. Pop-up hanya muncul bila versi GitHub lebih baru |
| **Hasil** | Semua uji lulus, 0 crash. 1 masalah ditemukan saat uji dan diperbaiki (UPD-1) |

## Cara kerja

![Pop-up versi baru di Menu Utama](../../../gambar/pembaruan.png)

1. Saat aplikasi dibuka, `CekPembaruan` (file baru `pembaruan.py`) meminta
   `https://api.github.com/repos/FazaRizkyA/ular-tangga-kuis/releases/latest` di **thread latar belakang**.
   Game tidak pernah menunggu; batas waktu 6 detik.
2. Nomor versi dibandingkan sebagai angka (`1.10` > `1.9`, `v1.9` = `1.9` = `1.9.0`).
3. Hasilnya:

   | Keadaan | Yang terjadi |
   | --- | --- |
   | Versi GitHub **lebih baru** | Pop-up "VERSI BARU TERSEDIA!" di Menu Utama: **NANTI** atau **UNDUH** (membuka halaman Releases) |
   | Versi GitHub **sama** | Tidak ada pop-up |
   | Versi GitHub lebih lama, tag aneh | Tidak ada pop-up |
   | Tanpa internet, timeout, GitHub membatasi akses, jawaban rusak | Tidak ada pop-up, tidak ada pesan error, game tetap normal |

4. Pop-up hanya tampil di **Menu Utama**. Bila hasil cek datang saat sedang bermain, pop-up menunggu sampai pemain kembali
   ke menu. Setelah ditutup, pop-up tidak muncul lagi sampai aplikasi dibuka ulang.
5. Yang dikirim ke GitHub hanya `User-Agent: UlarTanggaKuis/<versi>`. Tidak ada nama pemain atau data lain.
6. Di Android, **UNDUH** membuka browser lewat Intent (`pyjnius`); di PC lewat modul `webbrowser`.

## Perubahan kode

| File | Perubahan |
| --- | --- |
| `pembaruan.py` (baru) | `urai_versi()`, `lebih_baru()`, `ambil_dari_github()`, class `CekPembaruan` (atribut private + property, pengambil data bisa diganti untuk uji), `buka_halaman()` |
| `main.py` | Cek dimulai di `App.__init__`; `__periksa_pembaruan()` di `update()`; pop-up `__gambar_pembaruan()`; tombol NANTI / UNDUH; Back/Esc menutup pop-up; `cek_pembaruan_aktif()` mematikan cek saat dijalankan alat uji (driver layar dummy) |
| `buildozer.spec` | `android.permissions = INTERNET`; requirements + `openssl`, `certifi` (sertifikat https di Android), `pyjnius` (membuka browser) |
| `config.py` | `VERSI = "1.9"` |

## Masalah yang ditemukan dan diperbaiki

| Kode | Masalah | Perbaikan |
| --- | --- | --- |
| UPD-1 | Tombol **UNDUH** berada tepat di posisi tombol **MULAI**. Pop-up muncul ±0,3 detik setelah aplikasi dibuka, jadi pemain yang sedang mengetuk MULAI bisa tidak sengaja menekan UNDUH dan browser terbuka | Ketukan (dan Enter) pada **0,6 detik pertama** setelah pop-up muncul diabaikan (`JEDA_KETUK_PEMBARUAN`). Back/Esc tetap bisa menutup |

## Hasil uji

Semua log ada di [`log/`](log/).

| Uji | Cakupan | Hasil |
| --- | --- | --- |
| `alat/uji_logika.py` | **82 pemeriksaan**, 10 baru: baca versi, `1.10 > 1.9`, versi sama/lebih lama, GitHub v2.0/v1.9/v1.8, tanpa internet, timeout, jawaban rusak/batas akses | ✅ 82/82 |
| `alat/uji_antarmuka.py` | **34 pemeriksaan**, 9 baru: alat uji tidak menyentuh internet, pop-up tidak memotong permainan, muncul di menu, ketukan MULAI saat pop-up muncul diabaikan, tombol di belakang pop-up tidak bisa diketuk, NANTI, UNDUH, Back, versi sama/lama/aneh | ✅ 34/34 di PC, 2400×1080, 800×480, 1600×720 |
| [`skrip/fuzz_pembaruan.py`](skrip/fuzz_pembaruan.py) | 20.000 frame ketukan & tombol acak, pop-up dimunculkan ulang terus (±277 kali) | ✅ Tanpa crash di 3 ukuran layar, pop-up tidak pernah tampil di luar menu atau bersama dialog keluar |
| [`skrip/cek_github_asli.py`](skrip/cek_github_asli.py) | GitHub **sungguhan** | ✅ Terpasang 1.9 dan 1.8: "sudah versi terbaru" (tanpa pop-up) · terpasang 1.7: pop-up "Versi 1.8" muncul 0,26 detik · alamat tidak ada: diam (`URLError`) |
| Regresi | `uji_simulasi.py 12`, `kasus_v15.py` 23/23, `main_sentuh_v18.py`, `fuzz_ui_v17.py` 10.000 frame | ✅ Lulus |
| APK di emulator Android 13 (GitHub Actions) | Log `[UTK] cek pembaruan: ...` membuktikan https ke GitHub berjalan di HP | ✅ Terpasang, ±30 FPS, tanpa error Python. `[UTK] cek pembaruan: sudah versi terbaru (GitHub 1.8)` 0,57 detik setelah dibuka (sebelum v1.9 dirilis) |
| Setelah rilis v1.9 | `CekPembaruan` ke GitHub sungguhan | ✅ Terpasang 1.8: "versi baru 1.9 tersedia" · terpasang 1.9: "sudah versi terbaru" (tanpa pop-up) |
