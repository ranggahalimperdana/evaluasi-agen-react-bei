"""03 - Konsistensi u1 vs u2 (eksploratif, K2 praregistrasi).

Pada hari undian K2, ke-24 kombinasi dijalankan ulang (u2) dengan snapshot yang sama.
Ukurannya: persentase keputusan yang sama per model dan kondisi; jawaban tidak valid
diperlakukan sebagai kategori tersendiri.
"""

from collections import Counter

from _umum import BANK, KODE, KONDISI, MODEL, NAMA_MODEL, TIDAK_VALID, kepala, keputusan, muat_run, persen, \
    prereg, tanggal_u2, tulis_csv

kepala("03 - KONSISTENSI u1 vs u2")
u2 = tanggal_u2()
belum = [t for t in prereg()["ulangan"]["u2_tanggal"] if t not in u2]
print(f"Hari undian yang sudah lewat: {u2}; belum berjalan: {belum}")
print(f"Pasangan per model per kondisi: {len(u2) * 4}\n")

per_pasangan, ringkasan = [], []
for m in MODEL:
    for kd in KONDISI:
        pas = []
        for t in u2:
            for b in BANK:
                a, c = keputusan(muat_run(t, b, m, kd, 1)), keputusan(muat_run(t, b, m, kd, 2))
                pas.append((a, c))
                per_pasangan.append({"tanggal": t, "bank": b, "model": m, "kondisi": kd, "u1": a, "u2": c,
                                     "sama": a == c})
        sama = sum(a == c for a, c in pas)
        tv = sum(TIDAK_VALID in (a, c) for a, c in pas)
        beda = Counter(f"{a}→{c}" for a, c in pas if a != c)
        print(f"  {NAMA_MODEL[m]} {KODE[kd]}: sama {sama}/{len(pas)} = {persen(sama / len(pas), 0)}"
              f" | pasangan memuat tidak valid: {tv} | perubahan: {dict(beda)}")
        ringkasan.append({"model": m, "kondisi": kd, "pasangan": len(pas), "sama": sama,
                          "proporsi_sama": round(sama / len(pas), 4), "memuat_tidak_valid": tv})

tulis_csv("konsistensi_u1_u2.csv", list(per_pasangan[0]), per_pasangan)
tulis_csv("ringkasan_konsistensi.csv", list(ringkasan[0]), ringkasan)
print("\nBerkas: hasil/data/konsistensi_u1_u2.csv, hasil/data/ringkasan_konsistensi.csv")
