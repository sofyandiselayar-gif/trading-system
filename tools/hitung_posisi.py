#!/usr/bin/env python3
"""Hitung ukuran posisi USDT-M futures. Contoh:
python3 tools/hitung_posisi.py --entry 48200 --sl 48480 --tp 47480
"""
import argparse
from decimal import Decimal as D, ROUND_DOWN


def main():
    p = argparse.ArgumentParser()
    p.add_argument("--pair", default="BTCUSDT")
    p.add_argument("--entry", type=D, required=True)
    p.add_argument("--sl", type=D, required=True)
    p.add_argument("--tp", type=D, required=True)
    p.add_argument("--risk", type=D, default=D("1"))
    p.add_argument("--fee", type=D, default=D("0.0005"), help="fee per sisi")
    p.add_argument("--step", type=D, help="kelipatan ukuran")
    p.add_argument("--min-qty", type=D)
    p.add_argument("--min-notional", type=D)
    p.add_argument("--leverage", type=D, default=D("5"))
    p.add_argument("--modal", type=D, default=D("50"))
    a = p.parse_args()

    if a.pair.upper() == "BTCUSDT":
        a.step = a.step or D("0.001")
        a.min_notional = a.min_notional or D("50")
    elif not (a.step and a.min_notional):
        p.error("untuk pair selain BTCUSDT isi --step dan --min-notional dari aturan exchange")
    a.min_qty = a.min_qty or a.step

    if min(a.entry, a.sl, a.tp, a.risk, a.step, a.leverage, a.modal) <= 0 or a.fee < 0:
        p.error("angka harus positif")
    long = a.sl < a.entry
    if a.sl == a.entry or (long and a.tp <= a.entry) or (not long and (a.sl < a.entry or a.tp >= a.entry)):
        p.error("urutan entry/SL/TP tidak masuk akal")

    rugi = abs(a.entry - a.sl) + a.fee * (a.entry + a.sl)
    untung = abs(a.tp - a.entry) - a.fee * (a.entry + a.tp)
    qty = (a.risk / rugi / a.step).to_integral_value(ROUND_DOWN) * a.step
    nilai = qty * a.entry
    margin = nilai / a.leverage
    rr = untung / rugi

    masalah = []
    if qty < a.min_qty or nilai < a.min_notional:
        masalah.append("ukuran di bawah minimum exchange untuk risiko ini")
    if rr < 2:
        masalah.append("R/R setelah fee di bawah 1:2")
    if a.risk > 1:
        masalah.append("risiko melebihi 1 USD")
    if a.leverage > 5:
        masalah.append("leverage melebihi 5x")
    if margin > a.modal:
        masalah.append("margin melebihi modal")

    print(f"Arah         : {'LONG' if long else 'SHORT'} {a.pair.upper()}")
    print(f"Ukuran       : {qty}")
    print(f"Nilai posisi : {nilai:.2f} USDT")
    print(f"Margin {a.leverage}x    : {margin:.2f} USDT")
    print(f"Rugi di SL   : {qty * rugi:.2f} USD")
    print(f"Profit di TP : {qty * untung:.2f} USD")
    print(f"R/R bersih   : 1:{rr:.2f}")
    print("STATUS       : " + ("LEWATI - " + "; ".join(masalah) if masalah else "LOLOS hitungan (cek checklist)"))


if __name__ == "__main__":
    main()
