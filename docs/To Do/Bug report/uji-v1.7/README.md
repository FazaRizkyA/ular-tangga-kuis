# Optimalisasi & Uji Menyeluruh v1.7

| | |
| --- | --- |
| **Hari, tanggal** | Senin, 30 November 2026 |
| **Versi game** | **1.7** |
| **Tujuan** | Game terasa lambat ("slow motion") di HP Android. v1.7 mempercepat gambar layar di Android dan PC, lalu diuji ulang sebanyak mungkin |
| **Hasil** | Layar permainan di Android **±7× lebih cepat** digambar, gerakan tidak lagi melambat. 2 bug baru ditemukan dan diperbaiki (BUG-8, BUG-9). Semua uji lulus, 0 crash, 0 kesalahan logika. 900 soal diperiksa |

## Kenapa dulu terasa "slow motion"?

Ada dua penyebab yang saling memperparah:

1. **Setiap frame menggambar ulang semua hal dalam resolusi asli HP** (mis. 2400×1080). Panel kayu, ±80 bohlam,
   kartu soal, rumus, dan riwayat dihitung dan digambar lagi 60 kali per detik, padahal hampir semuanya tidak berubah.
   Di HP satu frame bisa butuh jauh lebih lama dari 1/60 detik.
2. **Batas langkah waktu animasi terlalu kecil** (`dt` maksimal 0,05 detik). Begitu satu frame lebih lama dari
   0,05 detik, sisa waktunya dibuang, sehingga bidak, dadu, dan hitung mundur benar-benar berjalan lebih lambat dari
   waktu sebenarnya. Inilah yang terlihat seperti slow motion.

## Yang diubah di v1.7

| Bagian | Perubahan | File |
| --- | --- | --- |
| Layar Android | Game digambar di layar logis 1280×720, lalu **SDL yang memperbesar** ke layar HP (`FULLSCREEN \| SCALED`). Tidak ada lagi gambar ukuran 2400×1080 yang dihitung Python | `main.py` |
| Kecepatan frame Android | Target **30 FPS** (`FPS_ANDROID`). Untuk game papan sudah halus, dan HP tidak cepat panas lalu melambat | `config.py`, `main.py` |
| Langkah waktu | Batas `dt` dinaikkan dari 0,05 ke **0,25 detik**, jadi animasi selalu mengikuti waktu nyata walau frame sesekali lambat | `main.py` |
| Latar papan | Panel skor, kartu soal (kepala kuning, garis, tulisan DETIK), dan karcis riwayat ikut dipanggang ke **gambar latar** sekali saja, tidak digambar ulang tiap frame | `main.py` |
| Panel & karcis | `papan_cat` dan `karcis` disimpan sebagai **sprite** siap tempel (cache berbatas 600) | `tampilan.py` |
| Bohlam | Setiap bohlam (ukuran × tingkat nyala 0–8) dibuat sekali sebagai sprite. Bohlam bingkai papan yang mati ikut dipanggang ke lapisan tetap; yang digambar tiap frame hanya yang menyala | `tampilan.py`, `papan.py` |
| Rumus & teks soal | Hasil pemenggalan baris, tinggi, dan gambar blok rumus disimpan di cache. Sebelumnya `Font.size` dipanggil ±130.000 kali per detik | `rumus.py` |
| Warna sorot papan | Lapisan redup/sorot petak dibuat sekali per ukuran | `papan.py` |
| PC tanpa GPU | Jendela memakai `RESIZABLE \| SCALED`, sama dengan Android | `main.py` |
| CI Android | Emulator mencatat FPS rata-rata (`[UTK] fps rata-rata ...`) ke artefak `kinerja.txt` | `.github/workflows/android.yml` |

Tampilan tidak berubah: tangkapan layar 1280×720 dan 1920×1080 sebelum dan sesudah optimalisasi identik.

## Hasil pengukuran

Diukur dengan alat baru `alat/ukur_kinerja.py` (waktu menggambar per frame, rata-rata semua layar).

| Jalur | v1.6 | v1.7 | Lebih cepat |
| --- | --- | --- | --- |
| Android, layar 2400×1080 (emulasi) | 10,75 ms | **2,36 ms** | **4,6×** |
| Android, layar permainan saja | 14,0 ms | **1,94 ms** | **7×** |
| PC dengan GPU, 1920×1080 (jendela asli) | 19,13 ms | **13,76 ms** | 1,4× |
| PC tanpa GPU | 10,62 ms | **4,74 ms** | 2,2× |

Angka di atas diukur di laptop. HP lebih lambat beberapa kali lipat, tetapi perbandingannya sama: pekerjaan per
frame di Android turun ke sekitar seperenamnya, ditambah target 30 FPS memberi waktu 33 ms per frame.

### Di emulator Android 13 (GitHub Actions)

Emulator tidak memakai GPU, jadi ini kondisi berat. v1.7 tetap stabil di sekitar 30 FPS sejak 10 detik pertama:

![Menu v1.7 di emulator Android 13](gambar/emulator_android13_menu.png)

## Bug baru yang ditemukan dan diperbaiki

| Kode | Masalah | Ditemukan oleh | Perbaikan |
| --- | --- | --- | --- |
| BUG-8 | Di mode `SCALED`, tombol **F11 / Alt+Enter** membuat game crash (`pygame.error: That operation is not supported`) | `fuzz_ui_v15.py`, semua ukuran layar | Di Android tombol layar penuh diabaikan (sudah layar penuh). Di PC dicoba `toggle_fullscreen()`, bila gagal jendela dibuat ulang dengan `FULLSCREEN \| SCALED` atau `RESIZABLE \| SCALED`. Pemeriksaan baru di `uji_antarmuka.py` |
| BUG-9 | Riwayat permainan menulis `naik tangga 19→35`, tetapi font Atkinson Hyperlegible **tidak punya huruf `→`**, sehingga tampil `19▯35` (kotak) di PC dan HP. Ada sejak v1.1 | Terlihat saat membuat video demo v1.7, lalu dipastikan dengan memeriksa glyph font | Panah diganti kata: `naik tangga 19 ke 35 (+5)`, `turun ular 34 ke 16` (`petak.py`). Pemeriksaan baru di `uji_antarmuka.py`: semua teks riwayat hanya memakai huruf yang ada di font |

### Temuan palsu dari skrip uji lama

`fuzz_ui_v15.py` (v1.5) memeriksa bahwa kanvas Android adalah **potongan** (subsurface) dari layar. Di v1.7 kanvas
Android **adalah layar itu sendiri** (mode `SCALED`), sehingga pemeriksaan lama selalu melapor "kanvas tidak lagi
menempel" walau tidak ada masalah. Salinan yang diperbarui ada di [`skrip/fuzz_ui_v17.py`](skrip/fuzz_ui_v17.py):
kanvas dianggap benar bila ia layar aktif **atau** potongan layar aktif.

### Alat uji yang diperbaiki

`alat/uji_memori.py` versi pertama selalu mencatat memori **0,0 MB** karena pemanggilan Windows gagal diam-diam,
sehingga "LULUS" saat itu tidak berarti. Sekarang memakai `K32GetProcessMemoryInfo` (Windows) atau `/proc` (Linux),
dan langsung gagal bila memori tidak bisa diukur.

## Hasil semua uji

Semua log ada di [`log/`](log/).

| Uji | Cakupan | Hasil |
| --- | --- | --- |
| `alat/uji_logika.py` | 65 pemeriksaan logika, OOP, bank soal 900, tata letak tangga | ✅ Semua lulus |
| `alat/uji_antarmuka.py` | PC, 2400×1080, 800×480, 1600×720 | ✅ **25/25** di keempat layar (baru: BUG-8, BUG-9) |
| `alat/uji_massal.py 10000` | **11.000 permainan** penuh, wasit independen | ✅ 0 pelanggaran |
| `skrip/fuzz_logika.py` | Seed 11–14, 4 × 3.000 permainan dengan urutan aksi acak | ✅ 0 pelanggaran |
| `skrip/fuzz_ui_v17.py` | 6 ukuran layar (PC, 2400×1080, 800×480, 1280×800, 1080×2400, 1600×720) × seed 21 & 22, masing-masing 20.000 frame ketukan/tombol acak, termasuk keluar-masuk aplikasi | ✅ 12 × 20.000 = **240.000 frame**, ±1.740 kali keluar-masuk aplikasi, **tanpa crash**, kanvas tidak pernah lepas |
| `uji-v1.5/skrip/kasus_v15.py` | 23 kasus tepi tim · PC, 2400×1080, 800×480 | ✅ 23/23 di ketiganya |
| `uji-v1.5/skrip/main_sentuh_v15.py` | Main penuh lewat ketukan · PC, 2400×1080, 800×480, 1600×720 | ✅ Semua ronde selesai |
| `alat/uji_simulasi.py` | 12 + 36 permainan lewat tampilan | ✅ Tanpa crash |
| `alat/uji_memori.py 60` (baru) | 60 permainan dalam satu proses · PC dan 2400×1080 | ✅ Stabil: PC 251,6 → 253,3 MB (+1,7 MB dari permainan ke-20 sampai ke-60), Android 215,3 → 171,3 MB. Cache sprite tetap 29 |
| `alat/audit_soal.py` (baru) + `skrip/audit_data.py` | 900 soal | ✅ Lihat bagian berikut |
| GitHub Actions: APK v1.7 di emulator Android 13 | Pasang, buka, catat FPS 50 detik | ✅ Terpasang, `scaled=True` (kanvas 1280×720), **FPS rata-rata 28,6 / 29,8 / 29,7 / 30,0 / 29,9** dari target 30, tanpa error Python. Log: [`log/11_emulator_android13_kinerja.txt`](log/11_emulator_android13_kinerja.txt) |

## Pemeriksaan semua soal (900)

| Pemeriksaan | Hasil |
| --- | --- |
| ID unik, teks soal tidak kembar, 4 pilihan berbeda, tidak ada pilihan kosong | ✅ Bersih |
| Spasi ganda, tanda baca ganda, kurung tidak seimbang | ✅ Bersih |
| Karakter yang tidak ada di font | ✅ Tidak ada |
| Soal terpotong / menimpa tombol di layar | ✅ 0 |
| Sebaran kunci A/B/C/D | ✅ Tepat 25/25/25/25 di setiap mapel dan tingkat |
| Kunci Matematika (300) | ✅ `soal.json` tidak berubah sejak v1.4. Pengecekan tim dengan sympy (`skrip/cek_mtk.py`, 300/300 benar) tetap berlaku |
| Fakta Penjas Orkes (300) | ✅ Dibaca satu per satu: aturan renang, sepak bola, bulu tangkis (ukuran lapangan, skor, organisasi, atlet, tahun). Tidak ada kunci yang salah |
| Fakta Sejarah Indonesia (300) | ✅ Dibaca satu per satu: praaksara, Hindu-Buddha, Islam, kolonial, pergerakan, proklamasi, revolusi, Orde Lama/Baru, Reformasi. Tidak ada kunci yang salah |
| Soal "sangat mirip" | 41 pasangan, semuanya soal **berbeda** dengan pola kalimat sama (mis. "Presiden pertama/kedua ...", Piala Thomas/Uber/Sudirman, FIFA/AFC/UEFA). Tidak perlu diubah |
| Kunci = satu-satunya pilihan terpanjang (SOAL-1) | ⚠️ Penjas 40/30/35 dan Sejarah 35/30/35 per 100 (wajarnya ±25). Matematika 5/3/1. Bukan kesalahan, tetapi siswa yang jeli bisa menebak dari panjang jawaban |

## Masih terbuka

| Kode | Status |
| --- | --- |
| AND-4 | Tetap perlu dicoba sekali di HP sungguhan: buka game → Home → buka lagi → lanjut main |
| KIN-1 | Coba APK v1.7 di HP yang sebelumnya slow motion. Bandingkan gerakan bidak dan dadu dengan v1.6 |
| SOAL-1 (opsional) | 205 soal Penjas & Sejarah kuncinya satu-satunya pilihan terpanjang. Perlu menulis ulang pengecoh satu per satu |
