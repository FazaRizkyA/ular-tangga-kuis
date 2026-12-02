# Revisi Aturan Ular & Uji Ulang v1.8

| | |
| --- | --- |
| **Hari, tanggal** | Rabu, 2 Desember 2026 |
| **Versi game** | **1.8** |
| **Revisi** | Di kepala ular muncul soal Sejarah Indonesia. Benar: tetap di kepala ular. Salah: turun. Sejarah Indonesia dihapus dari pilihan kategori |
| **Hasil** | Semua uji lulus, 0 crash, 0 kesalahan aturan. 1 masalah tampilan ditemukan dan diperbaiki |

## Aturan baru

![Soal ular: bidak di kepala ular 34 menjawab soal Sejarah Indonesia](../../../gambar/soal_ular.png)

1. Kategori yang bisa dipilih: **Matematika**, **Penjas Orkes**, **Campuran** (Matematika + Penjas, 200 soal per tingkat).
2. Setiap giliran tetap dimulai dengan soal Matematika/Penjas. Benar: +10 dan dadu terbuka.
3. Bila bidak **berhenti di kepala ular**, pemain yang sama menjawab **satu soal Sejarah Indonesia** sesuai tingkat papan
   (100 soal per tingkat, tidak berulang). Dadu terkunci selama soal ular.
   - **Benar:** +10 poin, bidak **tetap** di kepala ular, giliran pindah.
   - **Salah / waktu habis:** kunci ditampilkan, bidak **meluncur turun** ke ekor ular, giliran pindah.
4. Soal ular muncul **satu kali setiap mendarat** di kepala ular. Pemain yang bertahan di kepala ular tidak ditanya lagi di
   giliran berikutnya; ia menjawab soal biasa lalu bisa meninggalkan petak itu.
5. Soal Sejarah tidak meminjam mapel lain. Setelah 100 soal Sejarah tingkat itu keluar, soal Sejarah diacak ulang.

![Soal ular salah: kunci ditampilkan, bidak turun ke ekor ular](../../../gambar/turun_ular.png)

## Perubahan kode

| File | Perubahan |
| --- | --- |
| `config.py` | `KATEGORI = ["Matematika", "Penjas Orkes"]`, baru `KATEGORI_ULAR = "Sejarah Indonesia"`, `VERSI = "1.8"` |
| `petak.py` | Method polymorphism baru `soal_tantangan()`: `Petak` mengembalikan `None`, `PetakUlar` mengembalikan `KATEGORI_ULAR`. `PetakUlar.efek()` (turun) kini hanya dijalankan bila soal ular salah |
| `game.py` | `kocok_dadu()` tidak langsung menurunkan bidak di kepala ular. `selesai_animasi()` memulai soal ular (state `MENJAWAB`, pemain sama). `jawab()` dan `lanjut_setelah_hasil()` menangani hasil soal ular. Property baru `soal_ular`, `petak_ular` |
| `soal.py` | Campuran hanya Matematika + Penjas. Soal Sejarah tidak meminjam mapel lain; bila habis langsung diacak ulang |
| `main.py` | Kartu soal "AWAS ULAR! <nama>" dengan status merah, teks hasil "Tetap di petak X" / "Turun ke petak Y", animasi bidak meluncur turun setelah jawaban salah, label tombol "JAWAB SOAL ULAR" / "TURUN KE EKOR ULAR...", layar Cara Bermain diperbarui |

## Masalah yang ditemukan dan diperbaiki

| Kode | Masalah | Perbaikan |
| --- | --- | --- |
| UI-1 | Baris status kartu soal ular terlalu panjang dan terpotong ("…salah: tur…") | Teks dipendekkan menjadi "SOAL ULAR · Sejarah Indonesia · salah = turun ke 16" |
| ALAT-4 | Skrip tim `main_sentuh_v15.py` melapor "ketuk KOCOK tidak bereaksi" setelah soal ular benar | Bukan bug: soal ular benar memang tidak membuka dadu. Salinan v1.8 [`skrip/main_sentuh_v18.py`](skrip/main_sentuh_v18.py) disesuaikan |
| ALAT-5 | `fuzz_logika.py` (tim) memakai wasit aturan lama (ular langsung turun) | Salinan v1.8 [`skrip/fuzz_logika_v18.py`](skrip/fuzz_logika_v18.py) memakai aturan baru |

## Hasil uji

Semua log ada di [`log/`](log/).

| Uji | Cakupan | Hasil |
| --- | --- | --- |
| `alat/uji_logika.py` | **72 pemeriksaan** (baru: Campuran tanpa Sejarah, soal ular tidak berulang dan tidak meminjam, di setiap kepala ular ketiga kesulitan: soal muncul, dadu terkunci, benar tetap +10, salah turun, waktu habis turun) | ✅ 72/72 |
| `alat/uji_antarmuka.py` | PC, 2400×1080, 800×480, 1600×720 | ✅ 25/25 di keempat layar |
| `alat/uji_massal.py 10000` | **11.000 permainan**, wasit independen dengan aturan soal ular | ✅ 0 pelanggaran |
| `skrip/fuzz_logika_v18.py` | Seed 11–14, 4 × 3.000 permainan urutan aksi acak | ✅ 0 pelanggaran |
| `uji-v1.7/skrip/fuzz_ui_v17.py` | PC, 2400×1080, 800×480 × 20.000 frame | ✅ Tanpa crash |
| `skrip/main_sentuh_v18.py` | 12 ronde main lewat ketukan · PC dan 2400×1080 | ✅ Semua ronde selesai |
| `uji-v1.5/skrip/kasus_v15.py` | 23 kasus tepi tim · PC dan 2400×1080 | ✅ 23/23 |
| `alat/uji_simulasi.py` | 12 + 36 permainan lewat tampilan, termasuk animasi turun ular | ✅ Tanpa crash |
| `alat/uji_memori.py 60` | 60 permainan dalam satu proses | ✅ Stabil |
| Tangkapan layar alur soal ular | Benar (tetap di 34, skor 20) dan salah (turun 34 → 16) | ✅ Sesuai |

### Statistik 11.000 permainan (aturan baru)

| | Mudah | Sedang | Sulit |
| --- | --- | --- | --- |
| Rata-rata putaran sampai ada pemenang | 25,4 | 25,5 | 29,5 |
| Rata-rata putaran, Pass & Play | 24,1 | 27,6 | 38,1 |
| Berhenti di kepala ular per 100 langkah | 7,1 | 10,0 | 17,3 |
| Soal ular dijawab benar (bertahan) | 45,1% | 51,3% | 58,7% |
| Bot menjawab benar (target) | 45,1% (45%) | 65,1% (65%) | 85,1% (85%) |

**Catatan keseimbangan:** karena pemain bisa bertahan di kepala ular, permainan menjadi lebih cepat. Pass & Play
tingkat Sulit kini rata-rata 38 putaran (v1.7: 67). Urutan kesulitan tetap terasa (Mudah 24 → Sedang 28 → Sulit 38).
