#!/bin/bash
# Menjalankan ulang semua simulasi uji v1.5 (sekitar 14 menit di 4 CPU).
# Pakai dari folder utama repo:   bash "docs/To Do/Bug report/uji-v1.5/skrip/jalankan_semua.sh"
# Butuh: python3 (pygame terbaru) dan, untuk lingkungan setara APK, Python 3.10 + pygame==2.1.0
# lewat variabel PY310 (contoh: PY310=venv310/bin/python). Tanpa PY310, bagian itu dilewati.
set -u
R=$(cd "$(dirname "$0")/../../../../.." && pwd); cd "$R"
U="docs/To Do/Bug report/uji-v1.5"; K="docs/To Do/Bug report/skrip"; L="$U/log-ulang"; mkdir -p "$L"
P310=${PY310:-}; F='ALSA\|^Hello from'
export SDL_VIDEODRIVER=dummy SDL_AUDIODRIVER=dummy
cp docs/HASIL_UJI.md "$L/HASIL_UJI.cadangan.md"
tunggu() { while [ $(jobs -rp | wc -l) -ge 4 ]; do sleep 2; done; }
date -u +"mulai %F %T UTC" > "$L/00_waktu.txt"
for py in python3 $P310; do v=$([ $py = python3 ] && echo py313 || echo py310)
  $py alat/uji_logika.py 2>&1 | grep -v "$F" > "$L/01_uji_logika_$v.txt"
  for a in "" 2400x1080 800x480 1600x720; do $py alat/uji_antarmuka.py $a 2>&1 | grep -v "$F" > "$L/02_uji_antarmuka_${v}_${a:-pc}.txt"; done; done
( python3 alat/uji_massal.py 10000 2>&1 | grep -v "$F" > "$L/03_uji_massal_py313_10000.txt"
  [ -n "$P310" ] && $P310 alat/uji_massal.py 2000 2>&1 | grep -v "$F" > "$L/03_uji_massal_py310_2000.txt"
  cp "$L/HASIL_UJI.cadangan.md" docs/HASIL_UJI.md ) &
for sd in 11 12 13 14; do tunggu; ( python3 "$K/fuzz_logika.py" $sd 2>&1 | grep -v "$F" > "$L/04_fuzz_logika_py313_seed$sd.txt" ) & done
[ -n "$P310" ] && { tunggu; ( $P310 "$K/fuzz_logika.py" 15 2>&1 | grep -v "$F" > "$L/04_fuzz_logika_py310_seed15.txt" ) & }
for sd in 21 22; do for py in python3 $P310; do v=$([ $py = python3 ] && echo py313 || echo py310); for cfg in pc 2400x1080 1280x800 800x480 1080x2400; do
  tunggu; ( $py "$U/skrip/fuzz_ui_v15.py" $cfg $sd 20000 2>&1 | grep -v "$F" > "$L/05_fuzz_ui_${v}_${cfg}_seed$sd.txt" ) & done; done; done
for py in python3 $P310; do v=$([ $py = python3 ] && echo py313 || echo py310); for cfg in pc 2400x1080 1600x720 800x480; do
  [ $v = py313 ] && [ $cfg != pc ] && [ $cfg != 2400x1080 ] && continue
  tunggu; ( $py -u "$U/skrip/main_sentuh_v15.py" $cfg 8 2>&1 | grep -v "$F" > "$L/06_main_sentuh_${v}_$cfg.txt" ) & done; done
wait
for py in python3 $P310; do v=$([ $py = python3 ] && echo py313 || echo py310); for cfg in pc 2400x1080 800x480; do
  $py "$U/skrip/kasus_v15.py" $cfg 2>&1 | grep -v "$F" > "$L/07_kasus_v15_${v}_$cfg.txt"; done; done
python3 "$K/audit_data.py" 2>&1 | grep -v "$F" > "$L/08_audit_soal.txt"
python3 "$K/cek_mtk.py" > "$L/09_verifikasi_matematika.txt" 2>&1
date -u +"selesai %F %T UTC" >> "$L/00_waktu.txt"; echo "Log: $L"
