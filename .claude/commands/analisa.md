---
description: Analisa setup dari screenshot 1H dan 15m
disable-model-invocation: true
---
Analisa setup yang dilampirkan. Catatan dari pengguna: $ARGUMENTS

1. Baca `docs/trading-plan.md`, `docs/checklist.md`, dan `journal/jurnal.csv`.
2. Pastikan ada: screenshot 1H dan 15m, pair, jam WITA, mode demo/live. Jika ada yang kurang atau angka di chart tidak terbaca, TANYAKAN dan berhenti. Jangan menebak.
3. 1H: tentukan arah (long saja / short saja / menyamping). Menyamping = LEWATI.
4. 15m: cek pullback ke EMA 20 atau support/resistance, dan candle konfirmasi yang sudah close.
5. Jika setup valid, usulkan entry, SL, dan TP, lalu jalankan `python3 tools/hitung_posisi.py --pair <PAIR> --entry <ENTRY> --sl <SL> --tp <TP>`. Selain BTCUSDT, minta `--step` dan `--min-notional` dari aturan exchange. Jangan menaikkan `--risk`.
6. Cek satu per satu bagian "Sebelum entry" dan "Anti-FOMO". Item yang hanya pengguna tahu, tanyakan. Satu "tidak" = LEWATI.

Format jawaban: arah 1H, kondisi 15m, entry/SL/TP, hasil hitungan, kondisi yang membatalkan skenario, status.
Status: LEWATI + alasan, TUNGGU + apa yang ditunggu, atau MEMENUHI ATURAN (keputusan tetap di pengguna).
