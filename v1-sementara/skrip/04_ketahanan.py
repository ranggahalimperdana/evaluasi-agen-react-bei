"""04 - Ketahanan hasil: profil horizon T+1 s.d. T+5 dan uji kepekaan ambang (eksploratif).

Memakai kasus yang sama dengan 01 (26 Okt s.d. BATAS_LABEL). Horizon utama tetap T+5;
T+1 s.d. T+4 hanya profil eksploratif. Uji kepekaan mengganti ambang label 2% menjadi
1%, 1,5%, 2,5%, dan 3% (aturan butir 1 dengan ambang lain, Amandemen 1 A1.1).
Baseline momentum tidak ikut uji kepekaan karena aturan ambangnya di uji ini belum ditetapkan.
"""

from collections import Counter

from _umum import BANK, BATAS_LABEL, KODE, KONDISI, MODEL, NAMA_MODEL, harga_tutup, hari_bursa, inti, kepala, \
    keputusan, muat_run, pembanding, rsi, tanggal_resmi, tulis_csv

kepala("04 - KETAHANAN: PROFIL HORIZON DAN UJI KEPEKAAN AMBANG")
harga, hari = harga_tutup(), hari_bursa()
tanggal = tanggal_resmi(BATAS_LABEL)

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
print(f"Kasus: {len(pred)} ({tanggal[0]} s.d. {tanggal[-1]})\n")


def macro_f1(kunci: dict, nama: str) -> float:
    return inti.skor([(kunci[k], pred[k][nama]) for k in pred], tidak_valid_salah=True)["macro_f1"]


def kelas(persen: float, ambang: float) -> str:
    return "BUY" if persen > ambang else "SELL" if persen < -ambang else "HOLD"


print("Macro-F1 per horizon (ambang 2%); kolom pertama = sebaran kunci BUY/HOLD/SELL")
print(f"{'':16}" + "".join(f"{n:>16}" for n in NAMA))
horizon_rows = []
for h in (1, 2, 3, 4, 5):
    kunci = {}
    for (t, b) in pred:
        k = inti.kunci_jawaban(harga[b], t, h, hari)
        assert k["status"] == inti.STATUS_ADA
        kunci[(t, b)] = k["kunci"]
    sb = Counter(kunci.values())
    nilai = {n: macro_f1(kunci, n) for n in NAMA}
    print(f"T+{h} {sb['BUY']:>3}/{sb['HOLD']:>3}/{sb['SELL']:>3}" + "".join(f"{nilai[n]:>16.3f}" for n in NAMA))
    horizon_rows.append({"horizon": f"T+{h}", "kunci_buy": sb["BUY"], "kunci_hold": sb["HOLD"], "kunci_sell": sb["SELL"],
                         **{n: round(v, 4) for n, v in nilai.items()}})

NAMA_AMBANG = [n for n in NAMA if n != "Momentum 5 hari"]
print("\nMacro-F1 per ambang label (horizon T+5; momentum tidak diikutkan)")
print(f"{'':16}" + "".join(f"{n:>16}" for n in NAMA_AMBANG))
ambang_rows = []
for amb in (1.0, 1.5, 2.0, 2.5, 3.0):
    kunci = {}
    for (t, b) in pred:
        k = inti.kunci_jawaban(harga[b], t, 5, hari)
        kunci[(t, b)] = kelas(k["perubahan_persen"], amb)
        if amb == 2.0:
            assert kunci[(t, b)] == k["kunci"]  # pada 2% harus sama dengan inti.klasifikasi
    sb = Counter(kunci.values())
    nilai = {n: macro_f1(kunci, n) for n in NAMA_AMBANG}
    print(f"±{amb}% {sb['BUY']:>3}/{sb['HOLD']:>3}/{sb['SELL']:>3}" + "".join(f"{nilai[n]:>16.3f}" for n in NAMA_AMBANG))
    ambang_rows.append({"ambang_persen": amb, "kunci_buy": sb["BUY"], "kunci_hold": sb["HOLD"], "kunci_sell": sb["SELL"],
                        **{n: round(v, 4) for n, v in nilai.items()}})

selisih = [abs(r["Claude A"] - r["DeepSeek A"]) for r in ambang_rows]
print(f"\nSelisih Macro-F1 Claude A dan DeepSeek A di semua ambang: paling besar {max(selisih):.3f}")
tulis_csv("ketahanan_horizon.csv", list(horizon_rows[0]), horizon_rows)
tulis_csv("ketahanan_ambang.csv", list(ambang_rows[0]), ambang_rows)
print("Berkas: hasil/data/ketahanan_horizon.csv, hasil/data/ketahanan_ambang.csv")
