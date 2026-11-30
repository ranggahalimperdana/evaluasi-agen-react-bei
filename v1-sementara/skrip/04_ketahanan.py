"""04 - Ketahanan hasil: kinerja lengkap per horizon T+1 s.d. T+5 dan uji kepekaan ambang (eksploratif).

Memakai 76 kasus yang sama dengan 01 (26 Okt s.d. BATAS_LABEL) di setiap horizon, supaya hasil antarhorizon
bisa dibandingkan. Horizon utama tetap T+5; T+1 s.d. T+4 hanya eksploratif. Untuk setiap horizon dihitung
akurasi, Macro-F1, precision/recall/F1 per kelas, confusion matrix, dan perbandingan berpasangan yang sama
dengan 01 (H1, H2, H3, dan agen vs alur tetap). Hasil T+5 dicocokkan dengan hasil 01.

Uji kepekaan mengganti ambang label 2% menjadi 1%, 1,5%, 2,5%, dan 3% (Amandemen 1 A1.1). Baseline
momentum tidak ikut uji kepekaan karena aturan ambangnya di uji ini belum ditetapkan.
"""

import csv
from collections import Counter

from _umum import (BANK, BATAS_LABEL, DATA, KODE, KONDISI, MODEL, NAMA_MODEL, TIDAK_VALID, harga_tutup, hari_bursa,
                   inti, kepala, keputusan, muat_run, pembanding, rsi, tanggal_resmi, tulis_csv)

kepala("04 - KETAHANAN: KINERJA PER HORIZON T+1 S.D. T+5 DAN UJI KEPEKAAN AMBANG")
harga, hari = harga_tutup(), hari_bursa()
tanggal = tanggal_resmi(BATAS_LABEL)
KELAS = ("BUY", "HOLD", "SELL")

pred = {}
for t in tanggal:
    nilai_rsi = rsi(t)
    for b in BANK:
        row = {f"{NAMA_MODEL[m]} {KODE[kd]}": keputusan(muat_run(t, b, m, kd)) for m in MODEL for kd in KONDISI}
        row["RSI"] = pembanding.aturan_rsi(nilai_rsi[b])
        row["Momentum 5 hari"] = pembanding.momentum(harga[b], t, 5, hari)["keputusan"]
        row["Selalu BUY"], row["Selalu HOLD"] = "BUY", "HOLD"
        pred[(t, b)] = row
NAMA = list(next(iter(pred.values())))
PASANGAN = [("H1", "Claude A", "DeepSeek A"), ("H2", "Claude A", "Claude B"), ("H3", "DeepSeek A", "DeepSeek B"),
            ("RQ3", "Claude A", "Claude C"), ("RQ3", "DeepSeek A", "DeepSeek C")]
print(f"Kasus: {len(pred)} ({tanggal[0]} s.d. {tanggal[-1]}), sama di setiap horizon\n")


def label_horizon(h: int) -> dict:
    out = {}
    for (t, b) in pred:
        k = inti.kunci_jawaban(harga[b], t, h, hari)
        assert k["status"] == inti.STATUS_ADA, (t, b, h)
        out[(t, b)] = k["kunci"]
    return out


def kelas(persen: float, ambang: float) -> str:
    return "BUY" if persen > ambang else "SELL" if persen < -ambang else "HOLD"


horizon_rows, kinerja_rows, pasangan_rows, matriks_rows = [], [], [], []
for h in (1, 2, 3, 4, 5):
    label = label_horizon(h)
    skor = {n: inti.skor([(label[k], pred[k][n]) for k in pred], tidak_valid_salah=True) for n in NAMA}
    sl = Counter(label.values())
    print(f"=== Horizon T+{h} {'(utama)' if h == 5 else '(eksploratif)'}: distribusi label BUY {sl['BUY']}, "
          f"HOLD {sl['HOLD']}, SELL {sl['SELL']}")
    print(f"{'Agen / baseline':18}{'Benar':>7}{'Akurasi':>9}{'Macro-F1':>10}{'Rec BUY':>9}{'Rec HOLD':>10}{'Rec SELL':>10}")
    for n in NAMA:
        s = skor[n]; pk = s["per_kelas"]; sk = s["sebaran_keputusan"]
        print(f"{n:18}{s['benar']:>7}{s['akurasi']:>9.3f}{s['macro_f1']:>10.3f}{pk['BUY']['recall']:>9.2f}"
              f"{pk['HOLD']['recall']:>10.2f}{pk['SELL']['recall']:>10.2f}")
        baris = {"horizon": f"T+{h}", "nama": n, "n": s["n"], "benar": s["benar"], "akurasi": round(s["akurasi"], 4),
                 "macro_f1": round(s["macro_f1"], 4)}
        for k in KELAS:
            for j in ("precision", "recall", "f1"):
                baris[f"{j}_{k.lower()}"] = round(pk[k][j], 4)
        baris.update({"keputusan_buy": sk.get("BUY", 0), "keputusan_hold": sk.get("HOLD", 0),
                      "keputusan_sell": sk.get("SELL", 0), "tidak_valid": sk.get(TIDAK_VALID, 0)})
        kinerja_rows.append(baris)
        for k in KELAS:
            m = s["matriks"][k]
            matriks_rows.append({"horizon": f"T+{h}", "nama": n, "label": k, "jumlah_label": sl[k],
                                 "keputusan_buy": m.get("BUY", 0), "keputusan_hold": m.get("HOLD", 0),
                                 "keputusan_sell": m.get("SELL", 0), "tidak_valid": m.get(TIDAK_VALID, 0)})
            assert sum(m.values()) == sl[k]
    horizon_rows.append({"horizon": f"T+{h}", "label_buy": sl["BUY"], "label_hold": sl["HOLD"], "label_sell": sl["SELL"],
                         **{n: round(skor[n]["macro_f1"], 4) for n in NAMA}})
    print("Perbandingan berpasangan (selisih = kiri - kanan; deskriptif, tanpa uji):")
    for kode, a, b in PASANGAN:
        kiri = sum(1 for k in pred if pred[k][a] == label[k] and pred[k][b] != label[k])
        kanan = sum(1 for k in pred if pred[k][a] != label[k] and pred[k][b] == label[k])
        sama = sum(1 for k in pred if pred[k][a] == pred[k][b])
        sa, sb = skor[a], skor[b]
        print(f"  {kode:4} {a} vs {b:11}: selisih akurasi {sa['akurasi'] - sb['akurasi']:+.3f}, selisih Macro-F1 "
              f"{sa['macro_f1'] - sb['macro_f1']:+.3f}; hanya kiri benar {kiri}, hanya kanan benar {kanan}; "
              f"keputusan sama {sama}/{len(pred)}")
        pasangan_rows.append({"horizon": f"T+{h}", "kode": kode, "kiri": a, "kanan": b,
                              "selisih_akurasi": round(sa["akurasi"] - sb["akurasi"], 4),
                              "selisih_macro_f1": round(sa["macro_f1"] - sb["macro_f1"], 4),
                              "hanya_kiri_benar": kiri, "hanya_kanan_benar": kanan, "keputusan_sama": sama, "n": len(pred)})
    print()

# Hasil T+5 harus sama dengan hasil skrip 01 (dua skrip menghitung hal yang sama secara terpisah).
with open(DATA / "ringkasan_kinerja.csv", encoding="utf-8") as f:
    r01 = {r["nama"]: r for r in csv.DictReader(f)}
with open(DATA / "perbandingan_berpasangan.csv", encoding="utf-8") as f:
    p01 = list(csv.DictReader(f))
for r in (x for x in kinerja_rows if x["horizon"] == "T+5"):
    for kol in ("benar", "akurasi", "macro_f1", "recall_buy", "recall_hold", "recall_sell", "f1_buy", "f1_hold", "f1_sell"):
        assert abs(float(r[kol]) - float(r01[r["nama"]][kol])) < 1e-9, (r["nama"], kol)
for a, b in zip([x for x in pasangan_rows if x["horizon"] == "T+5"], p01, strict=True):
    for kol in ("kode", "kiri", "kanan"):
        assert a[kol] == b[kol]
    for kol in ("selisih_akurasi", "selisih_macro_f1", "hanya_kiri_benar", "hanya_kanan_benar", "keputusan_sama", "n"):
        assert abs(float(a[kol]) - float(b[kol])) < 1e-9, (a["kode"], kol)
print("Hasil T+5 di atas sama dengan hasil skrip 01: ya\n")

NAMA_AMBANG = [n for n in NAMA if n != "Momentum 5 hari"]
print("Macro-F1 per ambang label (horizon T+5; momentum tidak diikutkan)")
print(f"{'':16}" + "".join(f"{n:>16}" for n in NAMA_AMBANG))
ambang_rows = []
for amb in (1.0, 1.5, 2.0, 2.5, 3.0):
    label = {}
    for (t, b) in pred:
        k = inti.kunci_jawaban(harga[b], t, 5, hari)
        label[(t, b)] = kelas(k["perubahan_persen"], amb)
        if amb == 2.0:
            assert label[(t, b)] == k["kunci"]  # pada 2% harus sama dengan inti.klasifikasi
    sb = Counter(label.values())
    nilai = {n: inti.skor([(label[k], pred[k][n]) for k in pred], tidak_valid_salah=True)["macro_f1"] for n in NAMA_AMBANG}
    print(f"±{amb}% {sb['BUY']:>3}/{sb['HOLD']:>3}/{sb['SELL']:>3}" + "".join(f"{nilai[n]:>16.3f}" for n in NAMA_AMBANG))
    ambang_rows.append({"ambang_persen": amb, "label_buy": sb["BUY"], "label_hold": sb["HOLD"], "label_sell": sb["SELL"],
                        **{n: round(v, 4) for n, v in nilai.items()}})

sel_ambang = [abs(r["Claude A"] - r["DeepSeek A"]) for r in ambang_rows]
sel_horizon = [abs(r["Claude A"] - r["DeepSeek A"]) for r in horizon_rows]
print(f"\nSelisih Macro-F1 Claude A dan DeepSeek A: paling besar {max(sel_ambang):.3f} di semua ambang, "
      f"{max(sel_horizon):.3f} di semua horizon")
tulis_csv("ketahanan_horizon.csv", list(horizon_rows[0]), horizon_rows)
tulis_csv("kinerja_per_horizon.csv", list(kinerja_rows[0]), kinerja_rows)
tulis_csv("perbandingan_per_horizon.csv", list(pasangan_rows[0]), pasangan_rows)
tulis_csv("confusion_matrix_per_horizon.csv", list(matriks_rows[0]), matriks_rows)
tulis_csv("ketahanan_ambang.csv", list(ambang_rows[0]), ambang_rows)
print("File: hasil/data/ketahanan_horizon.csv, kinerja_per_horizon.csv, perbandingan_per_horizon.csv,")
print("      confusion_matrix_per_horizon.csv, ketahanan_ambang.csv")
