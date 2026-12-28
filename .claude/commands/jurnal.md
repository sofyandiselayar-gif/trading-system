---
description: Catat trade ke jurnal
disable-model-invocation: true
---
Catat trade ke `journal/jurnal.csv`. Data dari pengguna: $ARGUMENTS

1. Baca header `journal/jurnal.csv` dan ikuti urutan kolomnya.
2. Tanyakan data yang kurang. Jangan mengarang angka, alasan, atau kepatuhan aturan.
3. Format isi:
   - `tanggal`: YYYY-MM-DD, `jam`: HH:MM, waktu entry WITA (tanggal kalender sebenarnya, juga setelah tengah malam)
   - `mode`: demo | live, `status`: selesai | dilewati, `arah`: long | short
   - `ikut_aturan` dan `fomo`: ya | tidak
   - Desimal pakai titik. `hasil_bersih_usd` sudah dipotong fee, negatif jika rugi.
   - Teks yang berisi koma diapit tanda kutip ganda.
   - Peluang yang dilewati: `hasil_bersih_usd` dikosongkan.
4. Tambahkan satu baris di akhir file. Jangan mengubah baris lama kecuali diminta.
5. Jalankan `python3 tools/evaluasi.py` untuk memastikan file terbaca, lalu tampilkan baris yang dicatat.
6. Ingatkan jika berlaku: setelah 1 rugi jeda 30 menit, setelah 2 rugi atau 2 trade sesi selesai, setelah melanggar aturan 2 hari hanya demo.

Commit dan push hanya jika pengguna memintanya.
