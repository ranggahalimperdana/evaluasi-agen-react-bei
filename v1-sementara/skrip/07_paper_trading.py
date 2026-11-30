"""07 - Simulasi paper trading Rp1.000.000 (DI LUAR rancangan penelitian).

Penelitian ini tidak mengukur kinerja portofolio (pra-proposal Revisi 10). Simulasi ini hanya
gambaran tambahan dan bukan saran investasi.

Aturan:
- Modal Rp1.000.000 per strategi, dibagi rata ke 4 bank (Rp250.000 per bank). Saham boleh pecahan.
- Sinyal hari T (dibuat setelah pasar tutup) dieksekusi di harga pembukaan hari bursa berikutnya.
- BUY = beli kalau belum pegang; SELL = jual kalau pegang (tanpa short selling);
  HOLD, jawaban tidak valid, atau hari tanpa sinyal (6 Nov) = tidak berbuat apa-apa.
- Biaya beli 0,15% dan jual 0,25%. Semua posisi dijual di harga penutupan 27 Nov.
- Nilai harian = nilai kalau semua saham dijual di harga tutup hari itu (sudah dipotong biaya jual).
Varian: HOLD = jual dan keluar.
"""

from _umum import BANK, kepala, keputusan, muat_run, pembanding, bar_harga, hari_bursa, rsi, tanggal_resmi, \
    tulis_csv

kepala("07 - SIMULASI PAPER TRADING Rp1.000.000 (di luar rancangan penelitian)")
MODAL, BELI, JUAL = 1_000_000, 0.0015, 0.0025
bar, hari = bar_harga(), hari_bursa()
tutup = {b: {t: x["Close"] for t, x in bar[b].items()} for b in BANK}
SINYAL = [t for t in tanggal_resmi() if t < "2026-11-27"]      # eksekusi butuh harga hari berikutnya
TRADE = [h for h in hari if "2026-10-27" <= h <= "2026-11-27"]
assert all(h in bar[b] for b in BANK for h in TRADE)
print(f"Sinyal {SINYAL[0]} s.d. {SINYAL[-1]} ({len(SINYAL)} hari); transaksi {TRADE[0]} s.d. {TRADE[-1]} ({len(TRADE)} hari bursa)\n")


def sinyal_model(m, kd):
    return {(t, b): keputusan(muat_run(t, b, m, kd)) for t in SINYAL for b in BANK}


def sinyal_rsi():
    out = {}
    for t in SINYAL:
        r = rsi(t)
        out.update({(t, b): pembanding.aturan_rsi(r[b]) for b in BANK})
    return out


STRAT = {
    "Claude (agen + berita)": sinyal_model("claude", "agen_berita"),
    "DeepSeek (agen + berita)": sinyal_model("deepseek", "agen_berita"),
    "Claude (alur tetap)": sinyal_model("claude", "alur_tetap"),
    "DeepSeek (alur tetap)": sinyal_model("deepseek", "alur_tetap"),
    "Momentum 5 hari": {(t, b): pembanding.momentum(tutup[b], t, 5, hari)["keputusan"] for t in SINYAL for b in BANK},
    "RSI": sinyal_rsi(),
    "Beli & tahan (selalu BUY)": {(t, b): "BUY" for t in SINYAL for b in BANK},
}


def simulasi(sig, hold_keluar=False):
    kas = {b: MODAL / 4 for b in BANK}; lembar = {b: 0.0 for b in BANK}; masuk = {}
    kurva, transaksi, biaya, pegang = [("2026-10-26", MODAL)], [], 0.0, 0
    for h in TRADE:
        kemarin = hari[hari.index(h) - 1]
        for b in BANK:
            s, o = sig.get((kemarin, b)), bar[b][h]["Open"]
            if s == "BUY" and lembar[b] == 0:
                lembar[b] = kas[b] / (o * (1 + BELI)); biaya += kas[b] - lembar[b] * o
                masuk[b] = (h, o, kas[b]); kas[b] = 0.0
            elif (s == "SELL" or (hold_keluar and s == "HOLD")) and lembar[b] > 0:
                hasil = lembar[b] * o * (1 - JUAL); biaya += lembar[b] * o - hasil
                transaksi.append((b, *masuk[b][:2], h, o, hasil / masuk[b][2]))
                kas[b], lembar[b] = hasil, 0.0
            pegang += lembar[b] > 0
        kurva.append((h, sum(kas[b] + lembar[b] * bar[b][h]["Close"] * (1 - JUAL) for b in BANK)))
    for b in BANK:
        if lembar[b] > 0:
            c = bar[b][TRADE[-1]]["Close"]; hasil = lembar[b] * c * (1 - JUAL); biaya += lembar[b] * c - hasil
            transaksi.append((b, *masuk[b][:2], f"{TRADE[-1]} (tutup)", c, hasil / masuk[b][2])); kas[b] = hasil
    per_bank = {}
    for b in BANK:
        f = 1.0
        for x in transaksi:
            if x[0] == b:
                f *= x[5]
        per_bank[b] = f - 1
    return {"akhir": sum(kas.values()), "kurva": kurva, "transaksi": transaksi, "biaya": biaya,
            "pegang": pegang / (len(TRADE) * 4), "per_bank": per_bank}


def faktor_ulang(transaksi, b):
    """Hitung ulang cara kedua: hasil kali (harga jual x 0,9975) / (harga beli x 1,0015) per transaksi."""
    f = 1.0
    for x in transaksi:
        if x[0] == b:
            f *= (x[4] * (1 - JUAL)) / (x[2] * (1 + BELI))
    return f


hasil = {n: simulasi(s) for n, s in STRAT.items()}
print(f"{'Strategi':28}{'Nilai akhir':>14}{'Return':>9}{'Transaksi':>11}{'Waktu pegang':>14}{'Biaya':>9}"
      f" | Return per bank (BBCA / BBRI / BMRI / BBNI)")
ringkas, log_trx = [], []
for n, h in hasil.items():
    ulang = sum(MODAL / 4 * faktor_ulang(h["transaksi"], b) for b in BANK)
    assert abs(ulang - h["akhir"]) < 0.01, (n, ulang, h["akhir"])      # dua cara hitung harus sama
    assert abs(h["kurva"][-1][1] - h["akhir"]) < 0.01                    # titik akhir kurva = nilai akhir
    print(f"{n:28}{h['akhir']:>14,.0f}{(h['akhir'] / MODAL - 1) * 100:>8.2f}%{2 * len(h['transaksi']):>11}"
          f"{h['pegang'] * 100:>13.0f}%{h['biaya']:>9,.0f} | " + " / ".join(f"{h['per_bank'][b] * 100:+.1f}%" for b in BANK))
    ringkas.append({"strategi": n, "nilai_akhir": round(h["akhir"]), "return_persen": round((h["akhir"] / MODAL - 1) * 100, 2),
                    "transaksi_beli_jual": 2 * len(h["transaksi"]), "waktu_pegang_persen": round(h["pegang"] * 100, 1),
                    "biaya": round(h["biaya"]), **{f"return_{b}_persen": round(h["per_bank"][b] * 100, 2) for b in BANK}})
    for x in h["transaksi"]:
        log_trx.append({"strategi": n, "bank": x[0], "tanggal_beli": x[1], "harga_beli": x[2], "tanggal_jual": x[3],
                        "harga_jual": x[4], "faktor": round(x[5], 6), "return_persen": round((x[5] - 1) * 100, 2)})
print("(Transaksi dihitung sebagai jumlah beli + jual; nilai akhir sudah dicek dua cara dan sama.)")

print("\nVarian: HOLD = jual dan keluar")
varian = []
for n in ("Claude (agen + berita)", "DeepSeek (agen + berita)", "Momentum 5 hari", "Beli & tahan (selalu BUY)"):
    v = simulasi(STRAT[n], hold_keluar=True)
    print(f"  {n:28}{v['akhir']:>14,.0f}{(v['akhir'] / MODAL - 1) * 100:>8.2f}%")
    varian.append({"strategi": n, "nilai_akhir": round(v["akhir"]), "return_persen": round((v["akhir"] / MODAL - 1) * 100, 2)})

print("\nTitik terendah (nilai harian) dan transaksi rugi:")
minus = []
for n in ("Claude (agen + berita)", "DeepSeek (agen + berita)", "Beli & tahan (selalu BUY)"):
    h = hasil[n]
    t_min, v_min = min(h["kurva"], key=lambda x: x[1])
    bawah = [t for t, v in h["kurva"] if v < MODAL]
    rugi = [x for x in h["transaksi"] if x[5] < 1]
    print(f"  {n:28} terendah Rp{v_min:,.0f} ({(v_min / MODAL - 1) * 100:+.2f}%) pada {t_min}; di bawah modal "
          f"{bawah[0]} s.d. {bawah[-1]} ({len(bawah)} hari); transaksi rugi {len(rugi)} dari {len(h['transaksi'])}")
    for x in rugi:
        print(f"      rugi: {x[0]} beli {x[1]} @ {x[2]:.0f} -> jual {x[3]} @ {x[4]:.0f} = {(x[5] - 1) * 100:+.2f}%")
    minus.append({"strategi": n, "nilai_terendah": round(v_min), "tanggal_terendah": t_min,
                  "hari_di_bawah_modal": len(bawah), "transaksi_rugi": len(rugi), "transaksi_selesai": len(h["transaksi"])})

print("\nContoh hitungan manual: DeepSeek (agen + berita), BBCA, modal Rp250.000")
f_total = 1.0
for x in hasil["DeepSeek (agen + berita)"]["transaksi"]:
    if x[0] == "BBCA":
        f = (x[4] * (1 - JUAL)) / (x[2] * (1 + BELI)); f_total *= f
        print(f"  beli {x[1]} @ {x[2]:.0f} -> jual {x[3]} @ {x[4]:.0f}: ({x[4]:.0f} x 0,9975) / ({x[2]:.0f} x 1,0015) = {f:.4f}")
print(f"  Rp250.000 x {f_total:.4f} = Rp{250_000 * f_total:,.0f} ({(f_total - 1) * 100:+.1f}%)")

kurva_rows = []
for i, (t, _) in enumerate(hasil["Claude (agen + berita)"]["kurva"]):
    kurva_rows.append({"tanggal": t, **{n: round(h["kurva"][i][1]) for n, h in hasil.items()}})
dasar = "2026-10-26"
harga_rows = [{"tanggal": t, **{b: round((tutup[b][t] / tutup[b][dasar] - 1) * 100, 2) for b in BANK}}
              for t in [dasar] + TRADE]
print("\nPergerakan harga tutup (% dari 26 Okt): terendah dan akhir")
for b in BANK:
    t_min = min(TRADE, key=lambda t: tutup[b][t])
    print(f"  {b}: terendah {harga_rows[[r['tanggal'] for r in harga_rows].index(t_min)][b]:+.2f}% pada {t_min}; "
          f"27 Nov {harga_rows[-1][b]:+.2f}%")

tulis_csv("paper_trading_ringkasan.csv", list(ringkas[0]), ringkas)
tulis_csv("paper_trading_varian_hold_keluar.csv", list(varian[0]), varian)
tulis_csv("paper_trading_titik_terendah.csv", list(minus[0]), minus)
tulis_csv("paper_trading_transaksi.csv", list(log_trx[0]), log_trx)
tulis_csv("paper_trading_kurva_harian.csv", list(kurva_rows[0]), kurva_rows)
tulis_csv("pergerakan_harga_bank.csv", list(harga_rows[0]), harga_rows)
print("\nBerkas: hasil/data/paper_trading_*.csv, hasil/data/pergerakan_harga_bank.csv")
