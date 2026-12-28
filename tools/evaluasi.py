#!/usr/bin/env python3
"""Rekap jurnal. status: selesai | dilewati. mode: demo | live. jam: HH:MM WITA."""
import csv
import sys
from collections import defaultdict
from datetime import date, timedelta
from pathlib import Path

MODAL_AWAL = 50.0


def sesi(r):
    """Trade lewat tengah malam dihitung ke sesi hari sebelumnya."""
    d = date.fromisoformat(r["tanggal"].strip())
    if int(r["jam"].replace(".", ":").split(":")[0]) < 12:
        d -= timedelta(days=1)
    return d


def angka(s):
    return float(s.strip().replace(",", "."))


def main():
    path = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(__file__).parent.parent / "journal" / "jurnal.csv"
    with open(path, newline="", encoding="utf-8") as f:
        rows = [r for r in csv.DictReader(f) if r["status"].strip().lower() == "selesai"]
    if not rows:
        print("Jurnal belum berisi trade selesai.")
        return
    rows.sort(key=lambda r: (sesi(r), (int(r["jam"].replace(".", ":").split(":")[0]) + 12) % 24, r["jam"]))

    for mode in ("demo", "live"):
        t = [r for r in rows if r["mode"].strip().lower() == mode]
        if not t:
            continue
        usd = [angka(r["hasil_bersih_usd"]) for r in t]
        rs = [angka(r["hasil_bersih_usd"]) / angka(r["risiko_usd"]) for r in t]
        patuh = 100 * sum(r["ikut_aturan"].strip().lower() == "ya" for r in t) / len(t)
        fomo = sum(r["fomo"].strip().lower() == "ya" for r in t)
        saldo = puncak = dd = 0.0
        for x in usd:
            saldo += x
            puncak = max(puncak, saldo)
            dd = max(dd, puncak - saldo)

        print(f"\n== {mode.upper()} ==")
        print(f"Trade        : {len(t)}")
        print(f"Winrate      : {100 * sum(x > 0 for x in usd) / len(t):.0f}%")
        print(f"Total        : {sum(usd):+.2f} USD ({sum(rs):+.2f}R)")
        print(f"Rata-rata    : {sum(rs) / len(rs):+.2f}R")
        print(f"Drawdown max : {dd:.2f} USD")
        print(f"Ikut aturan  : {patuh:.0f}%")
        print(f"Trade FOMO   : {fomo}")

        hari, minggu = defaultdict(list), defaultdict(float)
        for r, x in zip(t, usd):
            hari[sesi(r)].append(x)
            minggu[sesi(r).isocalendar()[:2]] += x
        for d, xs in hari.items():
            if len(xs) > 2:
                print(f"PELANGGARAN  : {d} ada {len(xs)} trade (maksimal 2)")
            rugi = -sum(x for x in xs if x < 0)
            if rugi > 2.0001:
                print(f"PELANGGARAN  : {d} rugi {rugi:.2f} USD (batas 2)")
        for (th, mg), x in minggu.items():
            if x <= -5:
                print(f"BATAS MINGGU : {th} minggu {mg}, {x:.2f} USD")

        if mode == "demo":
            lolos = len(t) >= 30 and sum(rs) > 0 and patuh >= 90
            print("Syarat live  : " + ("TERPENUHI" if lolos else "BELUM (30 trade, total R positif, patuh >= 90%)"))
        else:
            modal = MODAL_AWAL + sum(usd)
            print(f"Modal        : {modal:.2f} USDT" + ("  -> STOP LIVE, kembali ke demo" if modal <= 40 else ""))


if __name__ == "__main__":
    main()
