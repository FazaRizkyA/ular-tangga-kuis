# Revisi PPT presentasi (disesuaikan ke v1.7)

| | |
| --- | --- |
| **Dibuat** | Senin, 30 November 2026 |
| **File yang direvisi** | Canva "Blue and White Modern Minimalist Presentation" (11 slide, isinya masih v1.3) |
| **Acuan** | Game **v1.7**, PRD terbaru, [`docs/HASIL_UJI.md`](../../HASIL_UJI.md), [laporan bug](../Bug%20report/README.md) |
| **Jumlah** | **10 revisi di 8 slide + 2 slide baru** (+ 1 slide opsional) |
| **Versi PDF** | [Revisi_PPT_v1.7.pdf](Revisi_PPT_v1.7.pdf) (siap dicetak / dibagikan) |

> **Status 1 Desember 2026:** semua revisi wajib dan 2 slide baru sudah diterapkan langsung di Canva (PPT kini 13 slide).
> Slide baru A ada di posisi 8, slide baru B di posisi 11. Font slide baru masih font bawaan Canva; samakan bila perlu.
> Slide opsional C belum dibuat.

Teks di kolom **Ganti menjadi** sudah final, tinggal disalin ke Canva. Gambar pengganti ada di folder
[`docs/gambar/`](../../gambar/). Unduh dengan klik gambarnya di GitHub, lalu tombol **Download raw file**.

## Daftar tugas

- [x] Slide 1 · versi
- [x] Slide 2 · gambar menu
- [x] Slide 3 · jumlah soal
- [x] Slide 3 · gambar papan & setup
- [x] Slide 4 · materi tiap mapel
- [x] Slide 6 · nama atribut private
- [x] Slide 7 · salah ketik
- [x] Slide 9 · nama file & PyInstaller
- [x] Slide 9 · jumlah pengujian
- [x] Slide 10 · versi
- [x] Slide baru A · Bank Soal & Exception Handling (setelah slide 7)
- [x] Slide baru B · Pengujian & Perbaikan Bug (setelah slide 9)
- [ ] (Opsional, belum) Slide baru C · Optimalisasi v1.7 (setelah slide baru B)

---

## Revisi slide yang sudah ada

### 1. Slide 1 (Judul)

| Sekarang | Ganti menjadi |
| --- | --- |
| `v1.3` (pojok kanan bawah) | `v1.7` |

### 2. Slide 2 (Konsep & Tampilan Menu Utama)

Gambar menu masih bertuliskan "versi 1.2". Ganti dengan **[`docs/gambar/menu.png`](../../gambar/menu.png)**
(sudah "versi 1.7"). Teks di slide ini sudah benar.

![menu v1.7](../../gambar/menu.png)

### 3. Slide 3 (Kelebihan) · teks

| Sekarang | Ganti menjadi |
| --- | --- |
| **Soal Tidak Membosankan:** Total 300 soal acak yang tidak berulang dalam satu sesi permainan. | **Soal Tidak Membosankan:** Total 900 soal, 100 soal per mapel untuk setiap tingkat kesulitan. Soal tidak berulang, termasuk saat Main Lagi. |

### 4. Slide 3 (Kelebihan) · gambar

Gambar papan di slide ini masih memakai letak tangga lama (tangga tampak menyambung) dan gambar setup masih
"300 soal". Ganti dengan:

| Gambar lama | Gambar baru |
| --- | --- |
| Papan permainan | [`docs/gambar/permainan_sulit.png`](../../gambar/permainan_sulit.png) |
| Layar Daftar Pemain | [`docs/gambar/pilih_pemain.png`](../../gambar/pilih_pemain.png) |
| Menu kecil di kanan atas | [`docs/gambar/menu.png`](../../gambar/menu.png) |

### 5. Slide 4 (Pengaturan Pemain, Mode, & Kategori Soal)

Ganti isi kotak **PILIHAN MATERI SOAL** menjadi:

```
• MATEMATIKA: bunga tunggal & majemuk, fungsi komposisi,
  fungsi invers, mean/median/modus
• PENJAS ORKES: renang, sepak bola, bulu tangkis
• SEJARAH INDONESIA: praaksara sampai Reformasi
• CAMPURAN: semua mapel diacak

100 soal per mapel di setiap tingkat kesulitan (900 soal)
```

(Tulis "PENJAS ORKES", bukan "PJOK", agar sama dengan tombol di game.)

### 6. Slide 6 (Encapsulation & Inheritance)

Atribut private di Python memakai **dua** garis bawah. Satu garis bawah artinya protected.

| Sekarang | Ganti menjadi |
| --- | --- |
| `(_skor )` | `(__skor)` |
| `(_posisi)` | `(__posisi)` |
| `(_state)` | `(__state)` |

### 7. Slide 7 (Polymorphism) · salah ketik

| Sekarang | Ganti menjadi |
| --- | --- |
| Pada Efek **Peta** (petak. efek()) | Pada Efek **Petak** (`petak.efek()`) |
| Bidak turun ke ekor **ula** | Bidak turun ke ekor **ular** |
| pemain dinyatakan **menan** | pemain dinyatakan **menang** |
| otomatis.**abg.r.n.a:ak** | otomatis. *(hapus "abg.r.n.a:ak")* |

### 8. Slide 9 (Cara Penggunaan & Pengujian) · nama file

| Sekarang | Ganti menjadi |
| --- | --- |
| Setup_UlarT anggaKuis_v1.3.exe (dikemas dengan **Pylnstaller** & Inno Setup) | Setup_UlarTanggaKuis_v1.7.exe (dikemas dengan **PyInstaller** & Inno Setup) |
| UlarTanggaKuis_v1.3.apk | UlarTanggaKuis_v1.7.apk |

### 9. Slide 9 (Cara Penggunaan & Pengujian) · pengujian

| Sekarang | Ganti menjadi |
| --- | --- |
| **Teruji Stabil:** Sudah lolos 44 pengujian otomatis dan 12 simulasi penuh sehingga aman dan siap digunakan. | **Teruji Stabil:** Lolos 65 uji logika, 25 uji antarmuka, dan 11.000 permainan simulasi tanpa satu pun kesalahan aturan. APK diuji otomatis di emulator Android (±30 FPS). |

### 10. Slide 10 (Kesimpulan)

| Sekarang | Ganti menjadi |
| --- | --- |
| Aplikasi Ular Tangga Kuis **v1.3** berhasil dibangun ... | Aplikasi Ular Tangga Kuis **v1.7** berhasil dibangun ... |

Slide 5, 8, dan 11 sudah benar.

---

## Slide baru

### Slide baru A · Bank Soal & Exception Handling (taruh setelah slide 7)

Bagian ini bernilai **15 poin** di rubrik, tetapi belum ada di PPT.

**Judul:** `BANK SOAL & EXCEPTION HANDLING`

**Kiri: Bank Soal**
```
• 900 soal disimpan di file soal.json, tidak ditulis di kode
• Tiap tingkat kesulitan: 100 soal per mapel
• Soal yang sudah keluar tidak muncul lagi
  (dicatat di __terpakai milik class BankSoal)
• Kunci jawaban Matematika dihitung oleh program
```

**Kanan: Exception Handling** (pakai kotak kode; ini potongan asli `BankSoal.muat()` di `soal.py`)
```python
try:
    with open(resource_path(path), encoding="utf-8") as f:
        data = json.load(f)
    ...
except FileNotFoundError:
    return False, "File soal tidak ditemukan"
except json.JSONDecodeError:
    return False, "Format soal.json rusak"
except Exception as e:
    return False, f"Gagal memuat soal: {e}"
```

**Kalimat bawah:** `Jika file hilang atau rusak, muncul pesan dan game tidak crash. Soal yang formatnya salah dilewati.`

Gambar pendukung (opsional): [`docs/gambar/rumus_pecahan.png`](../../gambar/rumus_pecahan.png)

### Slide baru B · Pengujian & Perbaikan Bug (taruh setelah slide 9)

**Judul:** `PENGUJIAN & PERBAIKAN BUG`

**Kiri: Hasil uji**

| Uji | Hasil |
| --- | --- |
| Uji logika | 65/65 lulus |
| Simulasi 11.000 permainan dengan wasit independen | 0 kesalahan |
| Uji antarmuka (PC & Android) | 25/25 lulus |
| Ketukan acak 240.000 frame di 6 ukuran layar | 0 crash |
| Pemeriksaan 900 soal | 0 kunci salah |

**Kanan: Bug yang ditemukan & diperbaiki (v1.5 – v1.7)**
```
• Nama "Bot 1" → error kini di kolom yang bisa diketik
• Nama panjang → tidak keluar kolom lagi
• Emoji & huruf yang tidak ada di font → otomatis dibuang
• Tombol Back Android di menu → muncul dialog keluar
• Tombol di HP → area sentuh diperbesar
• Game aman saat HP diminimalkan lalu dibuka lagi
• Game di HP tidak lagi lambat (v1.7, ±7× lebih ringan)
• Panah di riwayat tidak lagi tampil kotak (v1.7)
```

**Kalimat bawah (bukti tingkat kesulitan):**
`Mudah rata-rata 27 putaran, Sulit 67 putaran. Dadu adil: tiap angka muncul 16,6–16,7% dari 726.754 lemparan.`

### (Opsional) Slide baru C · Optimalisasi v1.7 (taruh setelah slide baru B)

Bagus untuk menjawab pertanyaan "apa yang kalian perbaiki setelah diuji di HP?".

**Judul:** `OPTIMALISASI ANDROID (v1.7)`

**Kiri: Masalah**
```
• Di HP, game terasa "slow motion"
• Penyebab 1: setiap frame semua gambar dihitung ulang
  di resolusi asli HP (2400 x 1080)
• Penyebab 2: waktu animasi dipotong saat frame lambat
```

**Kanan: Solusi & hasil**

| | Sebelum (v1.6) | Sesudah (v1.7) |
| --- | --- | --- |
| Waktu gambar layar permainan Android | 14,0 ms | 1,94 ms (±7× lebih cepat) |
| FPS di emulator Android 13 | tidak stabil | ±30 FPS stabil |

**Kalimat bawah:** `Gambar yang tidak berubah disimpan sekali (cache), layar diperbesar oleh GPU HP, dan animasi selalu mengikuti waktu nyata.`

---

Selesai? Centang daftar tugas di atas, lalu ekspor ulang PPT dari Canva.
