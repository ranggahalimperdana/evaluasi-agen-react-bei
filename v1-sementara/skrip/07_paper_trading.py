"""07 - Simulasi paper trading Rp1.000.000 per strategi per bank (DI LUAR rancangan penelitian).

Penelitian ini tidak mengukur kinerja portofolio (pra-proposal Revisi 10). Simulasi ini hanya
informasi tambahan dan bukan saran investasi.

Aturan umum:
- Modal Rp1.000.000 untuk SETIAP strategi di SETIAP bank; tiap bank dihitung terpisah.
  Gabungan empat bank = modal Rp4.000.000 per strategi. Saham dianggap bisa dibeli pecahan.
- Sinyal hari T dibuat setelah pasar tutup, jadi pembelian paling cepat di harga buka hari bursa berikutnya.
- Tanpa short selling. Biaya beli 0,15% dan jual 0,25%. Transaksi berjalan 27 Okt s.d. 27 Nov 2026.
- Nilai harian = nilai bila semua saham dijual di harga tutup hari itu (sudah dipotong biaya jual).

Simulasi 1, per horizon h = 1 s.d. 5 (T+5 utama, sesuai label penelitian):
- BUY di hari T saat tidak memegang saham = beli di harga buka T+1, jual di harga tutup T+h.
- Sinyal yang muncul saat masih memegang saham tidak dipakai. Sinyal di hari jual boleh dipakai lagi.
- SELL, HOLD, jawaban tidak valid, dan hari tanpa sinyal (6 Nov) = tidak membeli.
- BUY yang hari jualnya (T+h) jatuh setelah 27 Nov tidak dipakai.

Simulasi 2, ikut sinyal:
- BUY = beli kalau belum memegang; SELL = jual kalau memegang; HOLD, jawaban tidak valid, atau hari tanpa
  sinyal = tidak berbuat apa-apa. Beli dan jual di harga buka hari berikutnya. Posisi yang masih ada dijual di
  harga tutup 27 Nov. Varian: HOLD = jual dan keluar.
"""

from _umum import (BANK, KODE, NAMA_MODEL, bar_harga, harga_tutup, hari_bursa, inti, kepala, keputusan, muat_run,
                   pembanding, rsi, tanggal_resmi, tulis_csv)

kepala("07 - SIMULASI PAPER TRADING Rp1.000.000 PER STRATEGI PER BANK (di luar rancangan penelitian)")
MODAL, BELI, JUAL = 1_000_000, 0.0015, 0.0025          # MODAL = modal per strategi per bank
AWAL, AKHIR, HORIZON = "2026-10-26", "2026-11-27", (1, 2, 3, 4, 5)
bar, hari = bar_harga(), hari_bursa()
tutup = {b: {t: x["Close"] for t, x in bar[b].items()} for b in BANK}
assert tutup == harga_tutup()
SINYAL = [t for t in tanggal_resmi() if t < AKHIR]           # eksekusi butuh harga hari berikutnya
TRADE = [h for h in hari if "2026-10-27" <= h <= AKHIR]
assert all(h in bar[b] for b in BANK for h in TRADE)
print(f"Sinyal {SINYAL[0]} s.d. {SINYAL[-1]} ({len(SINYAL)} hari); transaksi {TRADE[0]} s.d. {TRADE[-1]} "
      f"({len(TRADE)} hari bursa)")
print(f"Modal Rp{MODAL:,.0f} per strategi per bank; gabungan empat bank = Rp{4 * MODAL:,.0f} per strategi\n")


def sinyal_model(m, kd):
    return {(t, b): keputusan(muat_run(t, b, m, kd)) for t in SINYAL for b in BANK}


def sinyal_rsi():
    out = {}
    for t in SINYAL:
        r = rsi(t)
        out.update({(t, b): pembanding.aturan_rsi(r[b]) for b in BANK})
    return out


KET = {"agen_berita": "agen + berita", "agen_tanpa_berita": "agen tanpa berita", "alur_tetap": "alur tetap"}
URUT = [("claude", "agen_berita"), ("deepseek", "agen_berita"), ("claude", "agen_tanpa_berita"),
        ("deepseek", "agen_tanpa_berita"), ("claude", "alur_tetap"), ("deepseek", "alur_tetap")]
STRAT = {f"{NAMA_MODEL[m]} {KODE[kd]} ({KET[kd]})": sinyal_model(m, kd) for m, kd in URUT}
STRAT.update({
    "RSI": sinyal_rsi(),
    "Momentum 5 hari": {(t, b): pembanding.momentum(tutup[b], t, 5, hari)["keputusan"] for t in SINYAL for b in BANK},
    "Selalu BUY": {(t, b): "BUY" for t in SINYAL for b in BANK},
    "Selalu HOLD": {(t, b): "HOLD" for t in SINYAL for b in BANK},
})


def faktor_ulang(transaksi):
    """Cara kedua: hasil kali (harga jual x 0,9975) / (harga beli x 1,0015) untuk setiap transaksi."""
    f = 1.0
    for x in transaksi:
        f *= (x["harga_jual"] * (1 - JUAL)) / (x["harga_beli"] * (1 + BELI))
    return f


def rp(x):
    return f"Rp{x:,.0f}".replace(",", ".")


def pr(x):
    return f"{x:+.2f}%"


# ---------------- Simulasi 1: per horizon ----------------
def simulasi_horizon(sig, b, h):
    kas, lembar, masuk, hari_jual = float(MODAL), 0.0, None, None
    kurva, transaksi, biaya, sesi = [(AWAL, float(MODAL))], [], 0.0, 0
    for d in TRADE:
        i = hari.index(d)
        t = hari[i - 1]                                         # hari sinyal (sinyal dibuat setelah tutup)
        if lembar == 0 and sig.get((t, b)) == "BUY" and i - 1 + h < len(hari) and hari[i - 1 + h] <= AKHIR:
            o = bar[b][d]["Open"]
            lembar = kas / (o * (1 + BELI)); biaya += kas - lembar * o
            masuk, hari_jual, kas = (t, d, o, kas), hari[i - 1 + h], 0.0
        if lembar > 0:
            sesi += 1
            if d == hari_jual:
                c = bar[b][d]["Close"]; hasil = lembar * c * (1 - JUAL); biaya += lembar * c - hasil
                transaksi.append({"bank": b, "tanggal_sinyal": masuk[0], "tanggal_beli": masuk[1],
                                  "harga_beli": masuk[2], "tanggal_jual": d, "harga_jual": c, "faktor": hasil / masuk[3]})
                kas, lembar, hari_jual = hasil, 0.0, None
        kurva.append((d, kas + lembar * bar[b][d]["Close"] * (1 - JUAL)))
    assert lembar == 0                                          # semua transaksi selesai paling lambat 27 Nov
    return {"akhir": kas, "kurva": kurva, "transaksi": transaksi, "biaya": biaya, "sesi": sesi}


def hitung_sinyal_buy(sig, b, h, transaksi):
    """Berapa BUY yang dipakai, tidak dipakai karena masih memegang saham, dan tidak dipakai karena lewat 27 Nov."""
    buy = [t for t in SINYAL if sig[(t, b)] == "BUY"]
    dipakai = {x["tanggal_sinyal"] for x in transaksi}
    lewat = [t for t in buy if t not in dipakai and hari[hari.index(t) + h] > AKHIR]
    pegang = [t for t in buy if t not in dipakai and t not in lewat]
    return len(buy), len(dipakai), len(pegang), len(lewat)


print("SIMULASI 1 - PER HORIZON: BUY di hari T -> beli di harga buka T+1, jual di harga tutup T+h")
hasil_h = {h: {n: {b: simulasi_horizon(s, b, h) for b in BANK} for n, s in STRAT.items()} for h in HORIZON}
h_ringkas, h_trx, h_kurva = [], [], []
for h in HORIZON:
    print(f"\n=== Horizon T+{h} {'(utama)' if h == 5 else '(eksploratif)'}: nilai akhir Rp1.000.000 per strategi per bank")
    print(f"{'Strategi':32}" + "".join(f"{b:>22}" for b in BANK) + f"{'Gabungan (modal 4 juta)':>28}{'Trx':>5}{'Rugi':>5}")
    for n, per in hasil_h[h].items():
        for b, x in per.items():
            assert abs(MODAL * faktor_ulang(x["transaksi"]) - x["akhir"]) < 0.01, (h, n, b)   # dua cara hitung sama
            assert abs(x["kurva"][-1][1] - x["akhir"]) < 0.01
            sebelum = None
            for tr in x["transaksi"]:
                i = hari.index(tr["tanggal_sinyal"])
                assert STRAT[n][(tr["tanggal_sinyal"], b)] == "BUY"
                assert hari[i + 1] == tr["tanggal_beli"] and hari[i + h] == tr["tanggal_jual"] <= AKHIR
                assert sebelum is None or tr["tanggal_sinyal"] >= sebelum          # tidak tumpang tindih
                sebelum = tr["tanggal_jual"]
            assert x["sesi"] == h * len(x["transaksi"])
        gab = sum(x["akhir"] for x in per.values())
        trx = [tr for x in per.values() for tr in x["transaksi"]]
        rugi = sum(1 for tr in trx if tr["faktor"] < 1)
        kurva_g = [(per[BANK[0]]["kurva"][i][0], sum(per[b]["kurva"][i][1] for b in BANK))
                   for i in range(len(per[BANK[0]]["kurva"]))]
        t_min, v_min = min(kurva_g, key=lambda a: a[1])
        sel = "".join("{:>22}".format(f"{rp(x['akhir'])} ({pr((x['akhir'] / MODAL - 1) * 100)})") for x in per.values())
        print(f"{n:32}{sel}{rp(gab) + ' (' + pr((gab / (4 * MODAL) - 1) * 100) + ')':>28}{len(trx):>5}{rugi:>5}")
        baris = {"horizon": f"T+{h}", "strategi": n}
        sinyal_info = [0, 0, 0, 0]
        for b, x in per.items():
            baris[f"nilai_akhir_{b}"] = round(x["akhir"])
            baris[f"return_{b}_persen"] = round((x["akhir"] / MODAL - 1) * 100, 2)
            baris[f"transaksi_{b}"] = len(x["transaksi"])
            sinyal_info = [a + c for a, c in zip(sinyal_info, hitung_sinyal_buy(STRAT[n], b, h, x["transaksi"]))]
        baris.update({"nilai_akhir_gabungan": round(gab), "return_gabungan_persen": round((gab / (4 * MODAL) - 1) * 100, 2),
                      "jumlah_transaksi": len(trx), "transaksi_untung": len(trx) - rugi, "transaksi_rugi": rugi,
                      "sinyal_buy": sinyal_info[0], "buy_dipakai": sinyal_info[1],
                      "buy_tidak_dipakai_masih_pegang": sinyal_info[2], "buy_tidak_dipakai_lewat_27_nov": sinyal_info[3],
                      "hari_pegang": sum(x["sesi"] for x in per.values()),
                      "hari_pegang_persen": round(sum(x["sesi"] for x in per.values()) / (4 * len(TRADE)) * 100, 1),
                      "biaya_gabungan": round(sum(x["biaya"] for x in per.values())),
                      "nilai_terendah_gabungan": round(v_min), "tanggal_terendah": t_min})
        assert sinyal_info[0] == sum(sinyal_info[1:])
        h_ringkas.append(baris)
        for b, x in per.items():
            for tr in x["transaksi"]:
                lab = inti.kunci_jawaban(tutup[b], tr["tanggal_sinyal"], h, hari)
                assert lab["status"] == inti.STATUS_ADA
                h_trx.append({"horizon": f"T+{h}", "strategi": n, "bank": b, "tanggal_sinyal": tr["tanggal_sinyal"],
                              "label": lab["kunci"], "return_label_persen": lab["perubahan_persen"],
                              "tanggal_beli": tr["tanggal_beli"], "harga_beli": tr["harga_beli"],
                              "tanggal_jual": tr["tanggal_jual"], "harga_jual": tr["harga_jual"],
                              "faktor": round(tr["faktor"], 6), "return_persen": round((tr["faktor"] - 1) * 100, 2)})
    for i, (tg, _) in enumerate(hasil_h[h]["Selalu HOLD"]["BBCA"]["kurva"]):
        h_kurva.append({"horizon": f"T+{h}", "tanggal": tg,
                        **{n: round(sum(hasil_h[h][n][b]["kurva"][i][1] for b in BANK)) for n in STRAT}})
print("\n(Setiap nilai akhir sudah dihitung dua cara, simulasi harian dan daftar transaksi, dan hasilnya sama.)")
print(f"Jumlah transaksi simulasi 1 (semua horizon dan strategi): {len(h_trx)}")

print("\nRingkasan return gabungan empat bank (modal Rp4 juta) per horizon:")
print(f"{'Strategi':32}" + "".join(f"{'T+' + str(h):>10}" for h in HORIZON))
for n in STRAT:
    print(f"{n:32}" + "".join(f"{pr(r['return_gabungan_persen']):>10}" for h in HORIZON
                              for r in h_ringkas if r["horizon"] == f"T+{h}" and r["strategi"] == n))

print("\nContoh hitungan satu transaksi (horizon T+5, DeepSeek A, BBCA, transaksi pertama):")
contoh = hasil_h[5]["DeepSeek A (agen + berita)"]["BBCA"]["transaksi"][0]
f = (contoh["harga_jual"] * (1 - JUAL)) / (contoh["harga_beli"] * (1 + BELI))
print(f"  sinyal {contoh['tanggal_sinyal']}; beli {contoh['tanggal_beli']} @ {contoh['harga_beli']:.0f} (harga buka); "
      f"jual {contoh['tanggal_jual']} @ {contoh['harga_jual']:.0f} (harga tutup)")
print(f"  ({contoh['harga_jual']:.0f} x 0,9975) / ({contoh['harga_beli']:.0f} x 1,0015) = {f:.4f} -> "
      f"Rp1.000.000 menjadi {rp(MODAL * f)}")


# ---------------- Simulasi 2: ikut sinyal ----------------
def simulasi_sinyal(sig, b, hold_keluar=False):
    """Satu strategi di satu bank dengan modal MODAL."""
    kas, lembar, masuk = float(MODAL), 0.0, None
    kurva, transaksi, biaya, pegang = [(AWAL, float(MODAL))], [], 0.0, 0
    for d in TRADE:
        s, o = sig.get((hari[hari.index(d) - 1], b)), bar[b][d]["Open"]
        if s == "BUY" and lembar == 0:
            lembar = kas / (o * (1 + BELI)); biaya += kas - lembar * o; masuk = (d, o, kas); kas = 0.0
        elif (s == "SELL" or (hold_keluar and s == "HOLD")) and lembar > 0:
            hasil = lembar * o * (1 - JUAL); biaya += lembar * o - hasil
            transaksi.append({"bank": b, "tanggal_beli": masuk[0], "harga_beli": masuk[1], "tanggal_jual": d,
                              "harga_jual": o, "faktor": hasil / masuk[2]})
            kas, lembar = hasil, 0.0
        pegang += lembar > 0
        kurva.append((d, kas + lembar * bar[b][d]["Close"] * (1 - JUAL)))
    if lembar > 0:
        c = bar[b][TRADE[-1]]["Close"]; hasil = lembar * c * (1 - JUAL); biaya += lembar * c - hasil
        transaksi.append({"bank": b, "tanggal_beli": masuk[0], "harga_beli": masuk[1],
                          "tanggal_jual": f"{TRADE[-1]} (tutup)", "harga_jual": c, "faktor": hasil / masuk[2]})
        kas = hasil
    return {"akhir": kas, "kurva": kurva, "transaksi": transaksi, "biaya": biaya, "pegang": pegang / len(TRADE)}


print("\n\nSIMULASI 2 - IKUT SINYAL: BUY = beli, SELL = jual, HOLD = tidak berbuat apa-apa")
hasil = {n: {b: simulasi_sinyal(s, b) for b in BANK} for n, s in STRAT.items()}
print("Nilai akhir Rp1.000.000 per strategi per bank (return dalam kurung):")
print(f"{'Strategi':32}" + "".join(f"{b:>22}" for b in BANK) + f"{'Gabungan (modal 4 juta)':>28}{'Trx':>5}{'Rugi':>5}")
ringkas, log_trx = [], []
for n, per in hasil.items():
    for b, x in per.items():
        assert abs(MODAL * faktor_ulang(x["transaksi"]) - x["akhir"]) < 0.01, (n, b)   # dua cara hitung harus sama
        assert abs(x["kurva"][-1][1] - x["akhir"]) < 0.01                               # titik akhir kurva = nilai akhir
    gab = sum(x["akhir"] for x in per.values())
    trx = [tr for x in per.values() for tr in x["transaksi"]]
    rugi = sum(1 for tr in trx if tr["faktor"] < 1)
    sel = "".join("{:>22}".format(f"{rp(x['akhir'])} ({pr((x['akhir'] / MODAL - 1) * 100)})") for x in per.values())
    print(f"{n:32}{sel}{rp(gab) + ' (' + pr((gab / (4 * MODAL) - 1) * 100) + ')':>28}{len(trx):>5}{rugi:>5}")
    baris = {"strategi": n}
    for b, x in per.items():
        baris[f"nilai_akhir_{b}"] = round(x["akhir"])
        baris[f"return_{b}_persen"] = round((x["akhir"] / MODAL - 1) * 100, 2)
        baris[f"transaksi_{b}"] = len(x["transaksi"])
    baris.update({"nilai_akhir_gabungan": round(gab), "return_gabungan_persen": round((gab / (4 * MODAL) - 1) * 100, 2),
                  "jumlah_transaksi": len(trx), "transaksi_untung": len(trx) - rugi, "transaksi_rugi": rugi,
                  "waktu_pegang_persen": round(sum(x["pegang"] for x in per.values()) / 4 * 100, 1),
                  "biaya_gabungan": round(sum(x["biaya"] for x in per.values()))})
    ringkas.append(baris)
    for tr in trx:
        log_trx.append({"strategi": n, "bank": tr["bank"], "tanggal_beli": tr["tanggal_beli"], "harga_beli": tr["harga_beli"],
                        "tanggal_jual": tr["tanggal_jual"], "harga_jual": tr["harga_jual"], "faktor": round(tr["faktor"], 6),
                        "return_persen": round((tr["faktor"] - 1) * 100, 2),
                        "nilai_akhir_dari_1_juta": round(MODAL * tr["faktor"])})
print("(Setiap nilai akhir sudah dihitung dua cara, simulasi harian dan daftar transaksi, dan hasilnya sama.)")
bh = hasil["Selalu BUY"]
for b in BANK:     # Selalu BUY pada simulasi 2 = buy & hold: satu kali beli 27 Okt, dijual 27 Nov
    assert len(bh[b]["transaksi"]) == 1 and bh[b]["transaksi"][0]["tanggal_beli"] == TRADE[0]
assert all(hasil["Selalu HOLD"][b]["akhir"] == MODAL for b in BANK)

print("\nVarian: HOLD = jual dan keluar (gabungan empat bank, modal 4 juta)")
varian = []
for n in STRAT:
    v = sum(simulasi_sinyal(STRAT[n], b, hold_keluar=True)["akhir"] for b in BANK)
    print(f"  {n:32} {rp(v)} ({pr((v / (4 * MODAL) - 1) * 100)})")
    varian.append({"strategi": n, "nilai_akhir_gabungan": round(v), "return_persen": round((v / (4 * MODAL) - 1) * 100, 2)})

print("\nTitik terendah nilai harian gabungan empat bank (modal 4 juta) dan transaksi rugi:")
minus, kurva_gab = [], {}
for n, per in hasil.items():
    kurva_gab[n] = [(per[BANK[0]]["kurva"][i][0], sum(per[b]["kurva"][i][1] for b in BANK))
                    for i in range(len(per[BANK[0]]["kurva"]))]
for n in STRAT:
    t_min, v_min = min(kurva_gab[n], key=lambda a: a[1])
    bawah = [t for t, v in kurva_gab[n] if v < 4 * MODAL - 0.5]
    trx = [tr for x in hasil[n].values() for tr in x["transaksi"]]
    rugi = [tr for tr in trx if tr["faktor"] < 1]
    print(f"  {n:32} terendah {rp(v_min)} ({pr((v_min / (4 * MODAL) - 1) * 100)}) pada {t_min}; "
          f"{len(bawah)} hari di bawah modal; transaksi rugi {len(rugi)} dari {len(trx)}")
    for tr in rugi:
        print(f"      rugi: {tr['bank']} beli {tr['tanggal_beli']} @ {tr['harga_beli']:.0f} -> jual {tr['tanggal_jual']} "
              f"@ {tr['harga_jual']:.0f} = {pr((tr['faktor'] - 1) * 100)}")
    minus.append({"strategi": n, "nilai_terendah_gabungan": round(v_min), "tanggal_terendah": t_min,
                  "hari_di_bawah_modal": len(bawah), "transaksi_rugi": len(rugi), "transaksi_selesai": len(trx)})

print("\nContoh hitungan manual: DeepSeek A (agen + berita), BBCA, modal Rp1.000.000")
f_total = 1.0
for tr in hasil["DeepSeek A (agen + berita)"]["BBCA"]["transaksi"]:
    f = (tr["harga_jual"] * (1 - JUAL)) / (tr["harga_beli"] * (1 + BELI)); f_total *= f
    print(f"  beli {tr['tanggal_beli']} @ {tr['harga_beli']:.0f} -> jual {tr['tanggal_jual']} @ {tr['harga_jual']:.0f}: "
          f"({tr['harga_jual']:.0f} x 0,9975) / ({tr['harga_beli']:.0f} x 1,0015) = {f:.4f}")
print(f"  Rp1.000.000 x {f_total:.4f} = {rp(MODAL * f_total)} ({pr((f_total - 1) * 100)})")

tanggal_kurva = [t for t, _ in kurva_gab["Selalu HOLD"]]
kurva_rows = [{"tanggal": t, **{n: round(kurva_gab[n][i][1]) for n in hasil}} for i, t in enumerate(tanggal_kurva)]
kurva_bank_rows = [{"tanggal": t, "bank": b, **{n: round(hasil[n][b]["kurva"][i][1]) for n in hasil}}
                   for b in BANK for i, t in enumerate(tanggal_kurva)]
harga_rows = [{"tanggal": t, **{b: round((tutup[b][t] / tutup[b][AWAL] - 1) * 100, 2) for b in BANK}}
              for t in [AWAL] + TRADE]
print("\nPergerakan harga tutup (% dari 26 Okt): terendah dan akhir")
for b in BANK:
    t_min = min(TRADE, key=lambda t: tutup[b][t])
    print(f"  {b}: terendah {(tutup[b][t_min] / tutup[b][AWAL] - 1) * 100:+.2f}% pada {t_min}; "
          f"27 Nov {harga_rows[-1][b]:+.2f}%")
print("\nHarga per lot (100 lembar) tertinggi saat beli, untuk cek apakah Rp1 juta cukup membeli satu lot:")
for b in BANK:
    o_maks = max(bar[b][t]["Open"] for t in TRADE)
    print(f"  {b}: harga buka tertinggi {o_maks:,.0f} -> satu lot {rp(o_maks * 100 * (1 + BELI))}")

tulis_csv("paper_trading_horizon_ringkasan.csv", list(h_ringkas[0]), h_ringkas)
tulis_csv("paper_trading_horizon_transaksi.csv", list(h_trx[0]), h_trx)
tulis_csv("paper_trading_horizon_kurva_harian.csv", list(h_kurva[0]), h_kurva)
tulis_csv("paper_trading_ringkasan.csv", list(ringkas[0]), ringkas)
tulis_csv("paper_trading_varian_hold_keluar.csv", list(varian[0]), varian)
tulis_csv("paper_trading_titik_terendah.csv", list(minus[0]), minus)
tulis_csv("paper_trading_transaksi.csv", list(log_trx[0]), log_trx)
tulis_csv("paper_trading_kurva_harian.csv", list(kurva_rows[0]), kurva_rows)
tulis_csv("paper_trading_kurva_per_bank.csv", list(kurva_bank_rows[0]), kurva_bank_rows)
tulis_csv("pergerakan_harga_bank.csv", list(harga_rows[0]), harga_rows)
print("\nFile: hasil/data/paper_trading_*.csv, hasil/data/pergerakan_harga_bank.csv")
