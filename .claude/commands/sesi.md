---
description: Persiapan sebelum sesi trading
disable-model-invocation: true
---
Bantu persiapan sesi. Catatan dari pengguna: $ARGUMENTS

1. Baca `docs/trading-plan.md`, `docs/checklist.md`, dan `journal/jurnal.csv`.
2. Tanyakan yang belum disebut: mode (demo/live), pair, dan jam WITA sekarang.
3. Tentukan jam amati dan jam boleh entry sesuai periode AS (standar atau daylight saving). Cek apakah bursa AS libur dan apakah ada berita/data besar AS. Jika tidak bisa diverifikasi, katakan dan minta pengguna mengeceknya.
4. Dari jurnal, cek per mode: rugi minggu ini (batas 5 USD), trade sesi ini (batas 2), rugi sesi ini (batas 2 USD), dan untuk live modal tersisa (stop di 40 USDT). Jika ada pelanggaran aturan dalam 2 hari terakhir, ingatkan hanya demo.
5. Untuk live, cek juga syarat 30 trade demo dengan `python3 tools/evaluasi.py` dan ingatkan soal platform berizin OJK.
6. Tampilkan janji sebelum sesi dan rutinitas 30 menit dari checklist.

Tutup dengan satu status: SIAP, atau LEWATI beserta alasannya.
