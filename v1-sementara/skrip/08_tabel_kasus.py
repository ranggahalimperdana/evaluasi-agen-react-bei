"""08 - Tabel per kasus untuk pengecekan manual.

Satu baris = satu bank pada satu hari bursa (26 Okt s.d. BATAS_DATA). Isinya: return dan
kunci jawaban T+1 s.d. T+5 (kosong = "menunggu" bila harganya belum ada), nilai RSI-14 dan
momentum beserta sinyal baseline, serta keputusan keenam kombinasi model x kondisi.
Tidak memuat berita, harga mentah, maupun narasi agen.
"""

from _umum import BANK, KODE, KONDISI, MODEL, NAMA_MODEL, harga_tutup, hari_bursa, inti, kepala, keputusan, \
    muat_run, pembanding, rsi, tanggal_resmi, tulis_csv

kepala("08 - TABEL PER KASUS")
harga, hari = harga_tutup(), hari_bursa()
baris = []
for t in tanggal_resmi():
    nilai_rsi = rsi(t)
    for b in BANK:
        r = {"tanggal": t, "bank": b}
        for h in (1, 2, 3, 4, 5):
            k = inti.kunci_jawaban(harga[b], t, h, hari)
            ada = k["status"] == inti.STATUS_ADA
            r[f"return_T{h}_persen"] = k["perubahan_persen"] if ada else ""
            r[f"kunci_T{h}"] = k["kunci"] if ada else "menunggu"
        mom = pembanding.momentum(harga[b], t, 5, hari)
        r.update({"rsi_14": nilai_rsi[b], "sinyal_rsi": pembanding.aturan_rsi(nilai_rsi[b]),
                  "momentum_5_hari_persen": mom["persen"], "sinyal_momentum": mom["keputusan"]})
        for m in MODEL:
            for kd in KONDISI:
                r[f"{NAMA_MODEL[m]} {KODE[kd]}"] = keputusan(muat_run(t, b, m, kd))
        baris.append(r)

lengkap = sum(1 for r in baris if r["kunci_T5"] != "menunggu")
print(f"Baris: {len(baris)} kasus ({baris[0]['tanggal']} s.d. {baris[-1]['tanggal']}); kunci T+5 sudah ada: {lengkap},"
      f" menunggu: {len(baris) - lengkap}")
print("Kolom:", ", ".join(baris[0]))
tulis_csv("tabel_kasus.csv", list(baris[0]), baris)
print("\nContoh 3 baris pertama (kunci T+5 dan keputusan kondisi A):")
for r in baris[:3]:
    print(f"  {r['tanggal']} {r['bank']}: return T+5 {r['return_T5_persen']}% -> {r['kunci_T5']} | "
          f"Claude A {r['Claude A']} | DeepSeek A {r['DeepSeek A']}")
print("\nBerkas: hasil/data/tabel_kasus.csv")
