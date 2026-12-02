# Ular Tangga Kuis

<p align="center">
  <a href="docs/video/demo_v1.9.mp4">
    <img src="docs/video/pratinjau_demo.webp" width="560" alt="Cuplikan video demo Ular Tangga Kuis v1.9">
  </a>
  <br>
  <a href="docs/video/demo_v1.9.mp4"><b>▶ Tonton video demo v1.9 (92 detik, dengan suara)</b></a>
  &nbsp;·&nbsp;
  <a href="https://github.com/FazaRizkyA/ular-tangga-kuis/releases/latest"><b>⬇ Unduh untuk Windows &amp; Android</b></a>
</p>

Game papan edukasi ular tangga berbasis kuis untuk **Windows dan Android**, 100% bisa dimainkan offline, dibuat dengan Python 3.12 + Pygame.
Versi terbaru: **1.9**.
Project Sumatif Akhir Semester Ganjil, SMK Krian 1 Sidoarjo 2026/2027 (XI PBTG).

### Sekilas

| | |
| --- | --- |
| **Platform** | Windows 10/11 (installer .exe) dan Android 7.0+ (APK), 100% bisa dimainkan offline |
| **Cek versi** (v1.9) | Bila terhubung internet, game diam-diam mengecek rilis terbaru di GitHub. Pop-up hanya muncul bila ada versi **lebih baru**; bila sama atau offline, tidak ada apa-apa |
| **Bank soal** | 900 soal: 3 kesulitan x 3 mapel x 100. Matematika & Penjas Orkes untuk soal giliran, Sejarah Indonesia untuk **soal ular** |
| **Mode** | Pass & Play 2-4 pemain atau vs Bot; kesulitan Mudah / Sedang / Sulit |
| **OOP** | Encapsulation, Inheritance, Polymorphism, ditandai komentar di kode |
| **Pengujian** | **Total 102.788 permainan simulasi + 1,16 juta frame uji antarmuka sejak v1.4, 0 crash** ([rekap](docs/HASIL_UJI.md#rekap-total-pengujian-v14--v18)) · 82 uji logika lulus · 11.000 permainan simulasi v1.8 dengan aturan soal ular, **0 pelanggaran** · 34 uji antarmuka (PC & Android) · 240.000 frame ketukan acak di 6 ukuran layar tanpa crash · 900 soal diperiksa · [optimalisasi v1.7: layar Android ±7× lebih cepat](docs/To%20Do/Bug%20report/uji-v1.7/README.md) · APK diuji di emulator Android 13 · [laporan bug: 14 dari 16 temuan diperbaiki](docs/To%20Do/Bug%20report/README.md) |

### Pintasan

| Ingin melihat... | Buka |
| --- | --- |
| Unduh game | [Releases terbaru](https://github.com/FazaRizkyA/ular-tangga-kuis/releases/latest) · [cara pasang](#unduh) |
| Hasil pengujian lengkap | [docs/HASIL_UJI.md](docs/HASIL_UJI.md) · [ringkasan](#pengujian) |
| Laporan bug & status perbaikan | [docs/To Do/Bug report](docs/To%20Do/Bug%20report/README.md) |
| Penerapan OOP | [penjelasan](#di-mana-prinsip-oop-berada-untuk-tanya-jawab) · [pemain.py](pemain.py) (Pemain, Bot) · [petak.py](petak.py) (Petak + turunan) |
| Exception handling | [penjelasan](#exception-handling) · [soal.py](soal.py) (`BankSoal.muat()`) |
| Alur permainan (game state) | [game.py](game.py) (`GameManager`) |
| Bank soal | [soal.json](soal.json) · naskah Penjas & Sejarah: [aset_sumber/soal/](aset_sumber/soal/) · pembuat soal Matematika: [alat/buat_soal_mtk.py](alat/buat_soal_mtk.py) |
| Aturan kesulitan, letak ular & tangga | [config.py](config.py) (`KESULITAN`) |
| Tampilan & program utama | [main.py](main.py) (`App`) · [tampilan.py](tampilan.py) · [rumus.py](rumus.py) |
| Alat uji | [alat/uji_logika.py](alat/uji_logika.py) · [alat/uji_massal.py](alat/uji_massal.py) · [alat/uji_antarmuka.py](alat/uji_antarmuka.py) · [alat/uji_simulasi.py](alat/uji_simulasi.py) · [alat/ukur_kinerja.py](alat/ukur_kinerja.py) · [alat/uji_memori.py](alat/uji_memori.py) · [alat/audit_soal.py](alat/audit_soal.py) |
| Build installer & APK | [cara build](#cara-build-installer) · [installer.iss](installer.iss) · [buildozer.spec](buildozer.spec) · [workflow APK](.github/workflows/android.yml) |
| Peran anggota | [anggota & peran](#anggota--peran) |
| Struktur folder & riwayat versi | [struktur](#struktur) · [riwayat versi](#riwayat-versi) |

Setiap giliran dimulai dengan satu soal **Matematika atau Penjas Orkes** (waktu 30 detik). Jawaban benar memberi
+10 poin dan membuka tombol **Kocok Dadu**; jawaban salah membuat giliran dilewati. Tangga: naik +5 poin.
**Kepala ular: soal Sejarah Indonesia.** Jawaban benar: +10 poin dan bidak **tetap** di kepala ular; salah atau
waktu habis: bidak **turun** ke ekor ular. Pemain pertama yang mendarat **tepat** di petak 64 menang (kelebihan
langkah memantul).

Papan 8 x 8 = 64 petak dengan tiga tingkat kesulitan:

| Kesulitan | Tangga | Ular | Bot menjawab benar |
| --- | --- | --- | --- |
| Mudah | 6 | 3 | sekitar 45% |
| Sedang | 5 | 5 | sekitar 65% |
| Sulit | 4 | 8 | sekitar 85% |

Letak tangga diperiksa otomatis (`alat/cek_tata_letak.py`): antar-tangga berjarak minimal 1,5 petak,
tidak segaris sehingga tidak tampak seperti satu tangga panjang, dan tidak ditindih ular.

Bank soal berisi **900 soal**: setiap tingkat kesulitan punya soal sendiri, **100 soal per mapel**.
Kategori yang bisa dipilih: **Matematika**, **Penjas Orkes**, atau **Campuran** (keduanya, 200 soal per tingkat).
**Sejarah Indonesia** (100 soal per tingkat) tidak dipilih di menu: soalnya hanya muncul saat bidak berhenti di kepala ular.
Soal Mudah berisi hal dasar, soal Sulit menuntut hitungan bertahap atau fakta yang lebih rinci.

| Mapel | Materi |
| --- | --- |
| Matematika | bunga tunggal & majemuk, fungsi komposisi, fungsi invers, mean/median/modus (25 soal per materi tiap tingkat) |
| Penjas Orkes | renang, sepak bola, bulu tangkis |
| Sejarah Indonesia | praaksara, Hindu-Buddha, Islam, kolonial, pergerakan, Jepang, proklamasi, revolusi, Orde Lama, Orde Baru, Reformasi |

Soal yang sudah keluar tidak akan muncul lagi, termasuk saat **Main Lagi**. Bila soal mapel terpilih habis,
soal diambil dari mapel lain pada tingkat yang sama; baru setelah ke-200 soal giliran tingkat itu keluar semua, soal diacak ulang.
Soal ular (Sejarah) tidak meminjam mapel lain: setelah 100 soal Sejarah tingkat itu keluar, soal Sejarah diacak ulang.

## Tangkapan layar

| | |
| --- | --- |
| ![Menu utama: papan nama stan pasar malam dengan untaian bohlam](docs/gambar/menu.png) | ![Layar Daftar Pemain: mode, jumlah pemain, kesulitan, nama, kategori soal](docs/gambar/pilih_pemain.png) |
| **Menu utama** (versi 1.4) | **Daftar pemain**: mode, 2-4 pemain, kesulitan, kategori; 100 soal per mapel tiap kesulitan |
| ![Permainan tingkat Sulit dengan 8 ular, papan skor, soal Penjas Orkes](docs/gambar/permainan_sulit.png) | ![Papan tingkat Mudah: 6 tangga dan 3 ular](docs/gambar/papan_mudah.png) |
| **Tingkat Sulit**: 8 ular, 4 tangga | **Tingkat Mudah**: 6 tangga, 3 ular |
| ![Soal ular: bidak di kepala ular 34 menjawab soal Sejarah Indonesia](docs/gambar/soal_ular.png) | ![Jawaban soal ular salah: bidak meluncur turun ke ekor ular](docs/gambar/turun_ular.png) |
| **Soal ular** (v1.8): berhenti di kepala ular, jawab soal Sejarah | **Salah**: kunci ditampilkan, bidak turun ke ekor ular |
| ![Soal fungsi invers dengan pilihan jawaban berupa pecahan bersusun](docs/gambar/rumus_pecahan.png) | ![Soal fungsi invers dengan pangkat -1 ditulis di atas](docs/gambar/rumus_invers.png) |
| **Rumus ditulis bersusun**: pecahan bergaris di pilihan jawaban | **Fungsi invers**: f<sup>-1</sup>(x) ditulis seperti di buku |
| ![Dadu 3D berguling di atas papan, soal invers baru dijawab benar](docs/gambar/dadu_3d.png) | ![Jawaban salah: kunci ditandai hijau, giliran pindah](docs/gambar/jawaban_salah.png) |
| **Dadu 3D** hasil render Blender | **Jawaban salah**: kunci ditunjukkan, giliran pindah |
| ![Bidak berjalan dengan jalur yang menyala](docs/gambar/bidak_berjalan.png) | ![Layar pemenang dengan peringkat dan pita juara](docs/gambar/pemenang.png) |
| **Jalur bidak menyala** petak demi petak | **Layar pemenang** + Main Lagi |

<details>
<summary>Layar Cara Bermain</summary>

![Layar Cara Bermain berisi aturan, tanda papan, dan tombol keyboard](docs/gambar/cara_bermain.png)

</details>

## Anggota & peran

| Peran | Nama | Kontribusi |
| --- | --- | --- |
| Perancang Logika/OOP | Faza, Erik, Ruly | pemain.py, petak.py, papan.py, game.py |
| Desainer GUI & Aset | Ade, Rama | main.py, tampilan.py, alat/buat_aset.py |
| Penyusun Bank Soal | Ganis, Nopal | soal.json, soal.py |
| Pengemas/Penguji | Nizam, Shesa | installer.iss, build.bat, alat/uji_logika.py |

## Cara menjalankan (dari kode sumber)

```bat
python -m venv venv
venv\Scripts\pip install -r requirements.txt
venv\Scripts\python main.py
```

Kontrol: klik mouse, atau keyboard **A-D / 1-4** untuk menjawab, **Spasi** untuk kocok dadu,
**M** suara nyala/mati, **F11** atau **Alt+Enter** layar penuh, **Esc** keluar (dengan konfirmasi).

Rumus di `soal.json` memakai tanda sederhana yang digambar oleh `rumus.py`: `\frac{a}{b}` untuk pecahan,
`x^{2}` untuk pangkat, `f^{-1}(x)` untuk invers, `√{48}` untuk akar, dan `∘` untuk komposisi fungsi.

`soal.json` disusun oleh `alat/buat_soal.py`: soal Matematika dibuat `alat/buat_soal_mtk.py` (kunci jawaban
dihitung program, pengecoh dari kesalahan umum siswa), soal Penjas dan Sejarah Mudah/Sulit ditulis di
`aset_sumber/soal/*.txt`. Letak kunci A-D diseimbangkan, 25 per huruf untuk setiap mapel dan tingkat.

## Cara build installer

Butuh Inno Setup 6. Dari folder `source_code` jalankan:

```bat
build.bat
```

Skrip ini menjalankan uji logika, lalu PyInstaller (`dist\UlarTanggaKuis\`), lalu Inno Setup.
Hasilnya: `..\installer\Setup_UlarTanggaKuis_v<VERSI>.exe`. Nomor versi cukup diubah di `config.py` (`VERSI`);
menu dan installer mengikuti otomatis.

## Riwayat versi

| Versi | Perubahan |
| --- | --- |
| 1.9 | **Cek versi terbaru otomatis:** saat aplikasi dibuka dan ada internet, modul baru `pembaruan.py` (class `CekPembaruan`) bertanya ke GitHub versi rilis terbaru di thread latar belakang. Bila versi GitHub lebih baru, Menu Utama menampilkan pop-up "VERSI BARU TERSEDIA!" (NANTI / UNDUH ke halaman Releases); bila sama, lebih lama, offline, atau GitHub tidak menjawab, tidak ada pop-up. Pop-up tidak pernah muncul di tengah permainan, dan ketukan 0,6 detik pertama diabaikan agar ketukan MULAI tidak tertekan UNDUH. Yang dikirim ke GitHub hanya nama aplikasi + nomor versi. APK kini meminta izin INTERNET. Uji logika 82, uji antarmuka 34 pemeriksaan |
| 1.8 | **Revisi aturan ular:** saat bidak berhenti di kepala ular muncul soal Sejarah Indonesia. Benar: +10 poin dan tetap di kepala ular; salah atau waktu habis: turun ke ekor ular. Sejarah Indonesia dihapus dari pilihan kategori (kini Matematika, Penjas Orkes, Campuran = Matematika + Penjas). Polymorphism baru `petak.soal_tantangan()`; uji logika 72 pemeriksaan; wasit uji massal dan fuzz logika ikut aturan baru |
| 1.7 | Optimalisasi besar untuk Android dan PC: game tidak lagi "slow motion" di HP. Android digambar di 1280×720 lalu diperbesar SDL (`SCALED`) dengan target 30 FPS; animasi selalu mengikuti waktu nyata; panel, bohlam, kartu soal, dan rumus disimpan sebagai gambar siap tempel. Layar permainan Android ±7× lebih cepat digambar, PC tanpa GPU 2,2×. Perbaikan F11/Alt+Enter di mode SCALED (BUG-8) dan panah riwayat yang tampil sebagai kotak (BUG-9, kini "19 ke 35"). Diuji 11.000 permainan, fuzz UI 6 ukuran layar, uji memori 60 permainan, dan pemeriksaan 900 soal. Alat baru `ukur_kinerja.py`, `uji_memori.py`, `audit_soal.py` |
| 1.6 | Perbaikan dari uji ulang tim v1.5: penanganan keluar-masuk aplikasi kini aktif di APK (pygame 2.1.0), emoji BMP (❤️ ☺) serta huruf Kiril/Han/Arab ikut dibuang dari nama, area sentuh SUARA tidak menindih kartu pemain, ketukan jawaban tepat walau kartu soal sedang meluncur; uji antarmuka jadi 23 pemeriksaan |
| 1.5 | Perbaikan dari laporan bug tim: nama kembar dengan bot ditandai di kolom yang bisa diketik, nama panjang tidak keluar kolom, tempelan teks dibatasi 20 huruf, emoji dibuang dari nama, nama dipotong '…' di peringkat; Android: tombol Back di Menu memunculkan dialog tutup aplikasi, area sentuh tombol SUARA & jawaban diperbesar, posisi keyboard sesuai layar, game aman saat diminimalkan lalu dibuka lagi. Uji baru `alat/uji_antarmuka.py` |
| 1.4 | Diuji 3.960 permainan simulasi tanpa pelanggaran (docs/HASIL_UJI.md). Bank soal menjadi 900 soal: tiap kesulitan punya 100 soal per mapel (Campuran 300). Matematika diganti ke materi bunga tunggal & majemuk, fungsi komposisi, fungsi invers, dan mean/median/modus; soal Penjas dan Sejarah tingkat Mudah dan Sulit ditambahkan |
| 1.3 | Letak tangga ditata ulang: tidak ada lagi tangga yang menempel atau segaris (dulu tampak seperti satu tangga panjang) dan tangga tidak ditindih ular; diperiksa otomatis oleh `alat/cek_tata_letak.py`. APK rilis bertanda tangan v1+v2+v3 |
| 1.2 | Versi Android (APK) dari kode yang sama: layar penuh landscape, kendali sentuh, keyboard layar; build APK otomatis lewat GitHub Actions |
| 1.1 | Papan 8 x 8 (64 petak); tingkat kesulitan Mudah/Sedang/Sulit; 300 soal tanpa pengulangan; rumus Matematika ditulis bersusun (pecahan, pangkat, akar); dadu 3D hasil render Blender; tampilan digambar di resolusi layar sehingga tajam saat layar penuh (F11) |
| 1.0 | Rilis pertama: papan 6 x 6, 45 soal, mode Pass & Play dan vs Bot |

## Struktur

```text
ular-tangga-kuis/
├── main.py                  # titik masuk: class App, loop Pygame, 5 layar
├── game.py                  # GameManager: game state, giliran, skor, timer, log
├── pemain.py                # Pemain + turunannya Bot
├── petak.py                 # Petak + PetakTangga, PetakUlar, PetakFinish
├── papan.py                 # Papan 8x8, letak ular & tangga per kesulitan
├── soal.py                  # Soal + BankSoal (membaca soal.json, tanpa pengulangan)
├── dadu.py                  # Dadu (angka acak 1-6)
├── dadu3d.py                # animasi dadu 3D (render Blender / cadangan kode)
├── rumus.py                 # PenataRumus: pecahan, pangkat, akar bersusun
├── tampilan.py              # komponen gambar: papan cat, bohlam, tombol, karcis
├── kanvas.py                # lapisan gambar di resolusi asli layar
├── config.py                # konstanta, kesulitan, palet warna, VERSI
├── soal.json                # bank soal: 900 soal (3 kesulitan x 3 mapel x 100)
├── icon.ico                 # ikon aplikasi Windows
├── requirements.txt         # pygame, pyinstaller, pillow
├── build.bat                # build .exe + installer Windows
├── installer.iss            # skrip Inno Setup
├── buildozer.spec           # konfigurasi APK Android
├── README.md · LICENSE · PRODUCT.md · DESIGN.md
├── assets/
│   ├── fonts/               # Bungee, Atkinson Hyperlegible (+ lisensi OFL)
│   ├── sounds/              # dadu, benar, salah, langkah, naik, turun, menang, klik
│   ├── dadu3d/              # dadu_1.png … dadu_6.png + info.json (gambar dadu 3D)
│   ├── icon.png
│   └── SUMBER_ASET.txt      # asal-usul setiap aset
├── aset_sumber/
│   ├── dadu.glb             # model 3D dadu (bahan render Blender)
│   └── soal/                # naskah soal Penjas & Sejarah tingkat Mudah dan Sulit
├── alat/                    # alat pengembang (tidak ikut installer)
│   ├── uji_logika.py        # 65 uji otomatis
│   ├── cek_tata_letak.py    # pemeriksa letak tangga & ular
│   ├── buat_soal.py         # menyusun soal.json (900 soal)
│   ├── buat_soal_mtk.py     # pembuat 300 soal Matematika
│   ├── uji_simulasi.py      # permainan penuh lewat tampilan (12 atau 36)
│   ├── uji_massal.py        # 11.000 permainan + wasit independen
│   ├── uji_antarmuka.py     # 25 uji input nama, tombol Back, sentuh, keluar-masuk, F11, huruf (PC & Android)
│   ├── ukur_kinerja.py      # waktu gambar per frame tiap layar (PC, GPU, emulasi HP)
│   ├── uji_memori.py        # 60 permainan dalam satu proses, memori harus stabil
│   ├── audit_soal.py        # periksa penulisan, kemiripan, sebaran kunci 900 soal
│   ├── tangkap_layar.py     # tangkapan layar semua layar
│   ├── buat_aset.py         # ikon & efek suara
│   ├── render_dadu_blender.py
│   └── buat_sheet_dadu.py
├── docs/
│   ├── gambar/              # tangkapan layar untuk README
│   └── video/               # video demo v1.9 + pratinjau
├── .github/workflows/
│   └── android.yml          # build APK otomatis (GitHub Actions)
└── .impeccable/             # catatan desain (arah visual & token)
```

| File | Isi |
| --- | --- |
| `main.py` | Class `App`: loop Pygame, 5 layar (menu, cara bermain, setup, papan, pemenang) |
| `game.py` | Class `GameManager`: game state, giliran, skor, timer, log |
| `pemain.py` | Class `Pemain` dan turunannya `Bot` |
| `petak.py` | Class `Petak` dan turunannya `PetakTangga`, `PetakUlar`, `PetakFinish` |
| `papan.py` | Class `Papan`: 64 petak, letak tangga & ular sesuai kesulitan, gambar papan |
| `soal.py` | Class `Soal` dan `BankSoal` (membaca `soal.json`) |
| `dadu.py` | Class `Dadu` |
| `pembaruan.py` | Class `CekPembaruan`: cek versi rilis terbaru di GitHub (latar belakang, diam bila offline), `buka_halaman()` membuka halaman unduhan |
| `tampilan.py` | Komponen gambar: papan cat, bohlam, karcis, tombol, kolom teks |
| `rumus.py` | Class `PenataRumus`: menggambar rumus seperti tulisan (pecahan bersusun bergaris, pangkat di atas, akar bergaris atas) |
| `dadu3d.py` | Class `DaduRender`: animasi dadu 3D hasil render Blender dari `aset_sumber/dadu.glb`; class `Dadu3D`: dadu kubus buatan kode sebagai cadangan |
| `aset_sumber/` | Model `dadu.glb` (tidak ikut installer). Render ulang: `D:\Blender\...\blender.exe -b -P alat\render_dadu_blender.py`, lalu `python alat\buat_sheet_dadu.py` |
| `config.py` | Konstanta, palet warna, `resource_path()` |
| `soal.json` | 900 soal: untuk tiap kesulitan (Mudah, Sedang, Sulit) 100 Matematika (bunga tunggal & majemuk, fungsi komposisi, fungsi invers, mean/median/modus), 100 Penjas Orkes (renang, sepak bola, bulu tangkis), 100 Sejarah Indonesia (khusus soal ular) |
| `icon.ico`, `assets/` | Ikon, font (.ttf), efek suara (.wav) |
| `alat/` | Alat pengembang: uji logika, pembuat aset, penangkap layar (tidak ikut installer) |

## Di mana prinsip OOP berada (untuk tanya-jawab)

Cari komentar penanda `# ENCAPSULATION`, `# INHERITANCE`, `# POLYMORPHISM` di kode.

- **Encapsulation**: `Pemain` (atribut `__skor`, `__posisi`; setter `skor` menolak nilai negatif;
  `pindah_ke()` menolak petak di luar 1-64), juga `Soal`, `BankSoal`, `Dadu`, `Papan`, `GameManager`.
- **Inheritance**: `Petak` → `PetakTangga`, `PetakUlar`, `PetakFinish`; `Pemain` → `Bot`
  (semua memanggil `super().__init__()`).
- **Polymorphism**: `GameManager.kocok_dadu()` cukup memanggil `petak.soal_tantangan()` dan `petak.efek(pemain)`;
  tiap jenis petak punya perilaku sendiri (kepala ular memberi soal Sejarah, efek turunnya baru dijalankan bila salah). `Papan.gambar()` memanggil `petak.gambar()` dan `petak.gambar_label()`.
  `pemain.pilih_jawaban(soal)`: manusia mengembalikan `None` (menunggu klik), `Bot` memilih sendiri.

## Exception handling

`BankSoal.muat()` membungkus pembacaan `soal.json` dengan `try ... except FileNotFoundError`,
`except json.JSONDecodeError`, dan `except Exception`. Bila file hilang atau rusak, menu menampilkan
pesan dan tombol Mulai dinonaktifkan; program tidak crash. Soal yang formatnya salah dilewati.
Font dan suara yang gagal dimuat juga ditangani (font bawaan / tanpa suara). Kesalahan tak terduga
saat bermain ditangkap di loop utama dan aplikasi kembali ke Menu Utama dengan pesan.

## Pengujian

`venv\Scripts\python alat\uji_logika.py` menguji otomatis kasus T2, T4-T12, T14 dari PRD, aturan kesulitan, soal tidak berulang,
jumlah soal per kesulitan dan mapel, letak tangga, soal ular di setiap kepala ular, cek versi GitHub (tanpa internet), dan apakah semua soal muat di layar (82 pemeriksaan).
`alat\uji_massal.py 10000` memainkan 11.000 permainan penuh dan memeriksa setiap giliran dengan wasit independen
(0 pelanggaran), `alat\uji_antarmuka.py` memeriksa 34 kasus input, sentuh, dan pop-up versi baru di PC maupun emulasi Android,
lalu `alat\uji_simulasi.py 36` memainkan 36 permainan lewat tampilan game tanpa crash.
`alat\ukur_kinerja.py` mengukur waktu gambar per frame, `alat\uji_memori.py` memastikan memori tidak terus naik,
dan `alat\audit_soal.py` memeriksa 900 soal. Laporan v1.9: [docs/To Do/Bug report/uji-v1.9](docs/To%20Do/Bug%20report/uji-v1.9/README.md).
Hasil lengkap dan statistiknya ada di **[docs/HASIL_UJI.md](docs/HASIL_UJI.md)**. T1, T3, T13 diuji manual lewat aplikasi dan installer.

## Sumber aset

Lihat `assets/SUMBER_ASET.txt`.

## Unduh

Semua file ada di halaman **[Releases](https://github.com/FazaRizkyA/ular-tangga-kuis/releases/latest)**:

| Perangkat | File | Cara pasang |
| --- | --- | --- |
| Windows 10/11 | `Setup_UlarTanggaKuis_v1.9.exe` | Jalankan, ikuti petunjuk. Tidak butuh internet atau hak admin. |
| HP/tablet Android 7.0+ | `UlarTanggaKuis_v1.9.apk` | Lihat langkah di bawah. |

**Memasang di HP Android:**

1. Buka halaman Releases di HP, unduh file `.apk`.
2. Ketuk file yang sudah terunduh. Bila muncul peringatan, izinkan **Instal aplikasi tidak dikenal** untuk browser/File Manager.
3. Ketuk **Instal**, lalu **Buka**. Game berjalan mendatar (landscape) dan bisa dimainkan 100% offline. Bila ada internet, game memberi tahu saat versi baru tersedia.

Di HP: ketuk jawaban dan tombol dadu dengan jari, ketuk kolom nama untuk memunculkan keyboard,
tombol **Kembali** memunculkan konfirmasi keluar.

APK dibuat otomatis oleh GitHub Actions (`.github/workflows/android.yml`) memakai `buildozer.spec`.

## Lisensi

Kode program dirilis dengan lisensi [MIT](LICENSE). Font Bungee dan Atkinson Hyperlegible memakai
SIL Open Font License 1.1 (file lisensinya ada di `assets/fonts/`).
