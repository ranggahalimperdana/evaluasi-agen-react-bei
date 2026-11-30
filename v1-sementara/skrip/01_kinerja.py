"""01 - Kinerja klasifikasi sementara (RQ1, RQ2, dan bagian kinerja RQ3).

Kasus: satu bank pada satu hari bursa, 26 Okt s.d. BATAS_LABEL (label T+5 sudah lengkap).
Kunci jawaban: return harga tutup T ke T+5, BUY > +2%, SELL < -2%, selain itu HOLD
(inti.kunci_jawaban). Jawaban tidak valid dihitung salah (inti.skor, tidak_valid_salah=True).
Deskriptif saja: tanpa uji McNemar dan tanpa interval kepercayaan.
"""

from _umum import (BANK, BATAS_LABEL, KODE, KONDISI, MODEL, NAMA_MODEL, TIDAK_VALID, angka, harga_tutup,
                   hari_bursa, inti, kepala, keputusan, muat_run, pembanding, rsi, tanggal_hilang, tanggal_resmi,
                   tulis_csv)

kepala("01 - KINERJA KLASIFIKASI SEMENTARA (RQ1, RQ2, RQ3 bagian kinerja)")
harga, hari = harga_tutup(), hari_bursa()
tanggal = tanggal_resmi(BATAS_LABEL)

kasus = []
for t in tanggal:
    nilai_rsi = rsi(t)
    for b in BANK:
        k = inti.kunci_jawaban(harga[b], t, 5, hari)
        assert k["status"] == inti.STATUS_ADA, (t, b, k)
        baris = {"tanggal": t, "bank": b, "kunci": k["kunci"],
                 "RSI": pembanding.aturan_rsi(nilai_rsi[b]),
                 "Momentum 5 hari": pembanding.momentum(harga[b], t, 5, hari)["keputusan"],
                 "Selalu BUY": "BUY", "Selalu HOLD": "HOLD"}
        for m in MODEL:
            for kd in KONDISI:
                r = muat_run(t, b, m, kd)
                assert r["model"]["cocok"], (t, b, m, kd)
                baris[f"{NAMA_MODEL[m]} {KODE[kd]}"] = keputusan(r)
        kasus.append(baris)

print(f"Tanggal dinilai : {len(tanggal)} hari bursa ({tanggal[0]} s.d. {tanggal[-1]})")
print(f"Tanggal hilang  : {tanggal_hilang(BATAS_LABEL)} (tidak diganti, sesuai K4)")
print(f"Kasus           : {len(kasus)} per model per kondisi")
sk = inti.skor([(x["kunci"], "HOLD") for x in kasus])["sebaran_kunci"]
print(f"Sebaran kunci T+5 (±2%): BUY {sk['BUY']}, HOLD {sk['HOLD']}, SELL {sk['SELL']}\n")

PELAKU = [f"{NAMA_MODEL[m]} {KODE[kd]}" for m in MODEL for kd in KONDISI] + \
         ["RSI", "Momentum 5 hari", "Selalu BUY", "Selalu HOLD"]
skor = {p: inti.skor([(x["kunci"], x[p]) for x in kasus], tidak_valid_salah=True) for p in PELAKU}

print(f"{'Pelaku':18}{'n':>4}{'Akurasi':>9}{'Macro-F1':>10}{'Rec BUY':>9}{'Rec HOLD':>10}{'Rec SELL':>10}"
      f"   Keputusan BUY/HOLD/SELL/tidak valid")
ringkasan = []
for p in PELAKU:
    s = skor[p]; pk = s["per_kelas"]; sb = s["sebaran_keputusan"]
    print(f"{p:18}{s['n']:>4}{angka(s['akurasi']):>9}{angka(s['macro_f1']):>10}{angka(pk['BUY']['recall'], 2):>9}"
          f"{angka(pk['HOLD']['recall'], 2):>10}{angka(pk['SELL']['recall'], 2):>10}   "
          f"{sb.get('BUY', 0)}/{sb.get('HOLD', 0)}/{sb.get('SELL', 0)}/{sb.get(TIDAK_VALID, 0)}")
    ringkasan.append({"pelaku": p, "n": s["n"], "benar": s["benar"], "akurasi": round(s["akurasi"], 4),
                      "macro_f1": round(s["macro_f1"], 4),
                      "recall_buy": round(pk["BUY"]["recall"], 4), "recall_hold": round(pk["HOLD"]["recall"], 4),
                      "recall_sell": round(pk["SELL"]["recall"], 4),
                      "f1_buy": round(pk["BUY"]["f1"], 4), "f1_hold": round(pk["HOLD"]["f1"], 4),
                      "f1_sell": round(pk["SELL"]["f1"], 4),
                      "keputusan_buy": sb.get("BUY", 0), "keputusan_hold": sb.get("HOLD", 0),
                      "keputusan_sell": sb.get("SELL", 0), "tidak_valid": sb.get(TIDAK_VALID, 0)})
tulis_csv("ringkasan_kinerja.csv", list(ringkasan[0]), ringkasan)

print("\nPerbandingan berpasangan (selisih = kiri - kanan; deskriptif, tanpa uji):")
PASANGAN = [("H1", "Claude A", "DeepSeek A"), ("H2", "Claude A", "Claude B"), ("H3", "DeepSeek A", "DeepSeek B"),
            ("RQ3", "Claude A", "Claude C"), ("RQ3", "DeepSeek A", "DeepSeek C")]
rows = []
for kode, a, b in PASANGAN:
    sa, sb_ = skor[a], skor[b]
    kiri = sum(1 for x in kasus if x[a] == x["kunci"] and x[b] != x["kunci"])
    kanan = sum(1 for x in kasus if x[a] != x["kunci"] and x[b] == x["kunci"])
    sama = sum(1 for x in kasus if x[a] == x[b])
    print(f"  {kode:4} {a} vs {b:11}: selisih akurasi {sa['akurasi'] - sb_['akurasi']:+.3f}, selisih Macro-F1 "
          f"{sa['macro_f1'] - sb_['macro_f1']:+.3f}; hanya kiri benar {kiri}, hanya kanan benar {kanan}; "
          f"keputusan sama {sama}/{len(kasus)}")
    rows.append({"kode": kode, "kiri": a, "kanan": b,
                 "selisih_akurasi": round(sa["akurasi"] - sb_["akurasi"], 4),
                 "selisih_macro_f1": round(sa["macro_f1"] - sb_["macro_f1"], 4),
                 "hanya_kiri_benar": kiri, "hanya_kanan_benar": kanan, "keputusan_sama": sama, "n": len(kasus)})
tulis_csv("perbandingan_berpasangan.csv", list(rows[0]), rows)

for p in ("Claude A", "DeepSeek A"):
    print(f"\nConfusion matrix {p} (baris = kunci, kolom = keputusan BUY/HOLD/SELL/tidak valid):")
    for k, row in skor[p]["matriks"].items():
        print(f"   {k:5}", [row.get(c, 0) for c in ("BUY", "HOLD", "SELL", TIDAK_VALID)])

print("\nBerkas: hasil/data/ringkasan_kinerja.csv, hasil/data/perbandingan_berpasangan.csv")
