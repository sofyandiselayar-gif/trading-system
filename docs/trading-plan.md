# Trading Plan v1

## Sebelum uang asli
Binance tidak tercantum sebagai pedagang berizin OJK. Tentukan platform legal dulu (cek daftar resmi OJK).
Jika pindah platform, cek ulang fee, minimum order, dan jam funding.

## Modal dan risiko
| Hal | Batas |
|---|---|
| Modal | 50 USDT |
| Risiko per trade | 1 USD |
| Rugi maksimal per sesi | 2 USD (2 kali rugi) |
| Rugi maksimal per minggu | 5 USD |
| Trade per sesi | maksimal 2 |
| Posisi terbuka | 1 |
| Margin | isolated, maksimal 5x |
| Stop live total | modal 40 USDT: kembali ke demo dan evaluasi |

## Pasar
- USDT-M perpetual (BTCUSDT), BUKAN BTC/USD Perp (COIN-M).
- Pair awal: BTC, ETH, SOL. Altcoin tambahan: volume besar, spread tipis, bukan koin baru listing.
- BTC dan altcoin sering bergerak searah, jadi tetap satu posisi.

## Jam (WITA)
| Periode AS | Buka bursa | Amati | Boleh entry |
|---|---|---|---|
| Waktu standar (November-Maret) | 22.30 | 22.30-22.45 | 22.45-00.30 |
| Daylight saving (Maret-November) | 21.30 | 21.30-21.45 | 21.45-23.30 |

- Lewati saat bursa AS libur atau ada data/berita besar.
- Funding Binance tiap 8 jam, salah satunya 00.00 WITA.
- Akhir sesi: batalkan limit yang belum terisi, tutup posisi terbuka.

## Setup: trend pullback
1. 1H: arah. Di bawah EMA 50 dengan lower high = short saja. Kebalikannya = long saja.
2. 15m: tunggu pullback ke EMA 20 atau support/resistance lama.
3. Entry setelah candle konfirmasi (pin bar / engulfing) sudah close. Pakai limit order.
4. Stop sedikit di luar swing terakhir.
5. Target minimal 2R setelah fee.

"Menyamping": harga bolak-balik melewati EMA 50 dan tidak ada higher high atau lower low yang jelas di 1H. Lewati.

## Ukuran posisi
    ukuran = risiko / (jarak stop + fee masuk + fee keluar per koin), dibulatkan ke bawah
- Fee taker 0,05% per sisi.
- BTCUSDT: kelipatan 0,001 BTC, minimum nilai order 50 USDT.
- Di bawah minimum = lewati. Risiko tidak dinaikkan.
- Slippage belum dihitung, rugi nyata bisa sedikit lebih besar.

## Uji sebelum live
30 trade demo/catatan manual. Lanjut live hanya jika total R positif setelah fee DAN minimal 90% trade ikut aturan.

## Evaluasi tiap Minggu
Total R, winrate, drawdown, pelanggaran aturan, trade FOMO, peluang yang dilewati.
