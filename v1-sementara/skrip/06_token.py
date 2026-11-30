"""06 - Jumlah token per model dan kondisi (analisis tambahan, tidak dipraregistrasi).

Per kasus pada eksekusi pertama (u1), termasuk jawaban yang diulang (token_total sudah
menjumlah semua percobaan). Token penalaran sudah termasuk dalam token keluaran.
Run yang pernah mencapai batas langkah kehilangan catatan token panggilan terakhirnya,
jadi jumlahnya dilaporkan. Konversi ke rupiah tidak dilakukan di v1.
"""

import statistics as st

from _umum import BANK, KODE, KONDISI, MODEL, NAMA_MODEL, kepala, muat_run, tanggal_resmi, tulis_csv

kepala("06 - JUMLAH TOKEN PER MODEL DAN KONDISI")
tanggal = tanggal_resmi()

per_run, ringkasan, cek = [], [], 0
for m in MODEL:
    for kd in KONDISI:
        masuk, keluar, nalar, batas = [], [], [], 0
        for t in tanggal:
            for b in BANK:
                r = muat_run(t, b, m, kd)
                tt = r["token_total"]
                s_in = sum((p.get("token") or {}).get("input_tokens", 0) or 0 for p in r["percobaan"])
                s_out = sum((p.get("token") or {}).get("output_tokens", 0) or 0 for p in r["percobaan"])
                cek += (s_in, s_out) != (tt["input_tokens"], tt["output_tokens"])
                kena = any(p.get("batas_langkah_tercapai") for p in r["percobaan"])
                masuk.append(tt["input_tokens"]); keluar.append(tt["output_tokens"])
                nalar.append(tt.get("reasoning_tokens") or 0); batas += kena
                per_run.append({"tanggal": t, "bank": b, "model": m, "kondisi": kd, "token_masukan": tt["input_tokens"],
                                "token_keluaran": tt["output_tokens"], "token_penalaran": tt.get("reasoning_tokens") or 0,
                                "jumlah_percobaan": len(r["percobaan"]), "pernah_batas_langkah": kena})
        total = st.mean(masuk) + st.mean(keluar)
        print(f"  {NAMA_MODEL[m]} {KODE[kd]}: rata-rata per kasus masukan {st.mean(masuk):,.0f} | keluaran {st.mean(keluar):,.0f}"
              f" (penalaran {st.mean(nalar):,.0f}) | total {total:,.0f} | pernah mencapai batas langkah: {batas}")
        ringkasan.append({"model": m, "kondisi": kd, "kasus": len(masuk), "masukan_rata2": round(st.mean(masuk)),
                          "keluaran_rata2": round(st.mean(keluar)), "penalaran_rata2": round(st.mean(nalar)),
                          "total_rata2": round(total), "pernah_batas_langkah": batas})

print(f"\nCek: token_total berbeda dari jumlah token semua percobaan pada {cek} run")
r = {(x["model"], x["kondisi"]): x["total_rata2"] for x in ringkasan}
print(f"Rasio DeepSeek A / Claude A: {r[('deepseek', 'agen_berita')] / r[('claude', 'agen_berita')]:.2f}x")
for m in MODEL:
    print(f"Rasio {NAMA_MODEL[m]} A / {NAMA_MODEL[m]} C: {r[(m, 'agen_berita')] / r[(m, 'alur_tetap')]:.2f}x")
tulis_csv("token_per_run.csv", list(per_run[0]), per_run)
tulis_csv("ringkasan_token.csv", list(ringkasan[0]), ringkasan)
print("Berkas: hasil/data/token_per_run.csv, hasil/data/ringkasan_token.csv")
