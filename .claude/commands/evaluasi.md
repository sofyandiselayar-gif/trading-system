---
description: Rekap dan evaluasi mingguan
disable-model-invocation: true
---
Buat evaluasi mingguan. Catatan dari pengguna: $ARGUMENTS

1. Baca `docs/trading-plan.md` dan `journal/jurnal.csv`, lalu jalankan `python3 tools/evaluasi.py` (rekap seluruh jurnal, demo dan live terpisah).
2. Laporkan total R, winrate, drawdown, pelanggaran aturan, dan trade FOMO. Sebutkan bahwa angka itu untuk seluruh jurnal, lalu rinci trade minggu ini.
3. Hitung dan ringkas peluang berstatus `dilewati`.
4. Jika script menandai rugi sesi sedikit di atas 2 USD, cek apakah penyebabnya hanya slippage dari dua stop. Sebutkan itu, tapi tetap tampilkan tandanya.
5. Beri satu hal yang sudah baik dan satu hal untuk diperbaiki minggu depan, berdasarkan data jurnal.
6. Jika trade selesai kurang dari 30, katakan sampelnya belum cukup dan jangan usulkan perubahan aturan.
7. Sampaikan status syarat live dan status modal dari hasil script.
