# Dokumentasi Ular Tangga Kuis

Versi game terbaru: **1.7** · [Unduh di Releases](https://github.com/FazaRizkyA/ular-tangga-kuis/releases/latest)

| Ingin melihat... | Buka |
| --- | --- |
| Video demo v1.7 (72 detik, dengan suara) | [`video/demo_v1.7.mp4`](video/demo_v1.7.mp4) |
| Ringkasan semua hasil pengujian (total 79.656 permainan + 1,1 juta frame) | [`HASIL_UJI.md`](HASIL_UJI.md#rekap-total-pengujian-v14--v17) |
| Daftar bug & status perbaikan | [`To Do/Bug report/`](To%20Do/Bug%20report/README.md) |
| Laporan terbaru: optimalisasi & uji menyeluruh v1.7 | [`To Do/Bug report/uji-v1.7/`](To%20Do/Bug%20report/uji-v1.7/README.md) |
| Daftar revisi PPT presentasi (+ PDF) | [`To Do/Revisi PPT/`](To%20Do/Revisi%20PPT/README.md) |
| Panduan belajar per job desk (PDF, 30 halaman) | [`Panduan/Panduan_Job_Desk_UlarTanggaKuis_v1.7.pdf`](Panduan/Panduan_Job_Desk_UlarTanggaKuis_v1.7.pdf) |
| Tangkapan layar game (untuk PPT / laporan) | [`gambar/`](gambar/) |

## Isi folder

```text
docs/
├── HASIL_UJI.md                 # ringkasan hasil uji semua versi (11.000 permainan simulasi, dll.)
├── gambar/                      # tangkapan layar game v1.7, 1280×720
├── video/
│   ├── demo_v1.7.mp4            # video demo 1920×1080
│   └── pratinjau_demo.webp      # cuplikan animasi untuk README
└── To Do/
    ├── Bug report/              # laporan bug & uji per versi
    │   ├── README.md            # daftar semua temuan + status
    │   ├── uji-v1.5/            # uji ulang tim (v1.5)
    │   ├── uji-v1.6/            # perbaikan & uji ulang v1.6
    │   ├── uji-v1.7/            # optimalisasi Android, BUG-8, BUG-9, pemeriksaan 900 soal
    │   └── log/ · skrip/ · gambar/   # bukti dan skrip uji tim (v1.4)
    └── Revisi PPT/              # daftar revisi slide + Revisi_PPT_v1.7.pdf
```

## Tangkapan layar

| Gambar | Isi |
| --- | --- |
| [`menu.png`](gambar/menu.png) | Menu utama |
| [`cara_bermain.png`](gambar/cara_bermain.png) | Layar cara bermain |
| [`pilih_pemain.png`](gambar/pilih_pemain.png) | Daftar pemain (mode VS Bot) |
| [`papan_mudah.png`](gambar/papan_mudah.png) | Papan tingkat Mudah |
| [`permainan_sulit.png`](gambar/permainan_sulit.png) | Permainan 4 pemain, tingkat Sulit |
| [`bidak_berjalan.png`](gambar/bidak_berjalan.png) | Bidak berjalan setelah dadu dikocok |
| [`dadu_3d.png`](gambar/dadu_3d.png) | Dadu 3D dilempar ke papan |
| [`jawaban_salah.png`](gambar/jawaban_salah.png) | Jawaban salah, giliran dilewati |
| [`rumus_pecahan.png`](gambar/rumus_pecahan.png) · [`rumus_invers.png`](gambar/rumus_invers.png) | Soal Matematika dengan rumus bersusun |
| [`pemenang.png`](gambar/pemenang.png) | Layar pemenang & peringkat |

Semua tangkapan dibuat ulang otomatis dari game dengan `python alat/tangkap_layar.py <folder>`.
