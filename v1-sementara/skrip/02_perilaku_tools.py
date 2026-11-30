"""02 - Perilaku pemanggilan tools (RQ3) dan kesamaan keputusan agen vs alur tetap.

Tidak membutuhkan label harga, jadi memakai semua run resmi sampai BATAS_DATA.
Perilaku dibaca dari percobaan yang jawabannya disimpan (percobaan terakhir).
Putaran = langkah agen yang memanggil alat; G = get_stock_data, N = search_news.
"""

import statistics as st
from collections import Counter

from _umum import BANK, MODEL, NAMA_MODEL, KODE, kepala, keputusan, muat_run, persen, tanggal_resmi, tulis_csv

kepala("02 - PERILAKU TOOLS (RQ3) DAN KESAMAAN KEPUTUSAN AGEN vs ALUR TETAP")
tanggal = tanggal_resmi()
print(f"Data: {len(tanggal)} hari bursa ({tanggal[0]} s.d. {tanggal[-1]}), {len(tanggal) * 4} run per model per kondisi\n")

per_run, ringkasan = [], []
for kd in ("agen_berita", "agen_tanpa_berita"):
    for m in MODEL:
        total, g, n_, ronde, pola, kueri, kata = [], [], [], [], Counter(), Counter(), []
        batas = ulang = pakai_berita = 0
        for t in tanggal:
            for b in BANK:
                r = muat_run(t, b, m, kd)
                p = r["percobaan"][-1]
                rr = [s["tool_calls"] for s in p["langkah"] if s.get("role") == "agent" and s.get("tool_calls")]
                nama = [c["name"] for rd in rr for c in rd]
                q = [str(c["args"].get("query", "")).strip() for rd in rr for c in rd if c["name"] == "search_news"]
                pl = "→".join("+".join(sorted("G" if c["name"] == "get_stock_data" else "N" for c in rd)) for rd in rr) or "-"
                total.append(len(nama)); g.append(nama.count("get_stock_data")); n_.append(nama.count("search_news"))
                ronde.append(len(rr)); pola[pl] += 1; kueri.update(q); kata += [len(x.split()) for x in q]
                batas += bool(p.get("batas_langkah_tercapai")); ulang += len(r["percobaan"]) > 1; pakai_berita += bool(q)
                per_run.append({"tanggal": t, "bank": b, "model": m, "kondisi": kd, "status": r["status"],
                                "jumlah_percobaan": len(r["percobaan"]), "panggilan_alat": len(nama),
                                "get_stock_data": nama.count("get_stock_data"), "search_news": nama.count("search_news"),
                                "putaran": len(rr), "pola": pl, "kueri_search_news": " | ".join(q),
                                "batas_langkah_tercapai": bool(p.get("batas_langkah_tercapai"))})
        nrun = len(total)
        label = f"{NAMA_MODEL[m]} {KODE[kd]}"
        print(f"[{label}] {nrun} run")
        print(f"   panggilan tools per run: rata-rata {st.mean(total):.2f} (median {st.median(total)}, min {min(total)}, maks {max(total)})")
        print(f"   get_stock_data per run : {st.mean(g):.2f} | search_news per run: {st.mean(n_):.2f} (run yang mencari berita: {pakai_berita}/{nrun})")
        print(f"   putaran per run        : rata-rata {st.mean(ronde):.2f}; distribusi {dict(sorted(Counter(ronde).items()))}")
        print(f"   pola teratas           : {pola.most_common(4)}")
        print(f"   batas langkah tercapai : {batas} run (percobaan tersimpan) | run yang diulang: {ulang}")
        if kueri:
            print(f"   query search_news      : {sum(kueri.values())} panggilan, {len(kueri)} query unik, rata-rata {st.mean(kata):.1f} kata")
            print(f"   query teratas          : {kueri.most_common(6)}")
        print()
        ringkasan.append({"model": m, "kondisi": kd, "run": nrun, "panggilan_rata2": round(st.mean(total), 3),
                          "get_stock_data_rata2": round(st.mean(g), 3), "search_news_rata2": round(st.mean(n_), 3),
                          "putaran_rata2": round(st.mean(ronde), 3), "kueri_unik": len(kueri),
                          "kata_per_kueri": round(st.mean(kata), 2) if kata else "",
                          "batas_langkah_tercapai": batas, "run_diulang": ulang})

print("Kesamaan keputusan agen dengan berita (A) dan alur tetap (C), semua hari:")
kesamaan = []
for m in MODEL:
    sama = sum(keputusan(muat_run(t, b, m, "agen_berita")) == keputusan(muat_run(t, b, m, "alur_tetap"))
               for t in tanggal for b in BANK)
    n = len(tanggal) * 4
    print(f"   {NAMA_MODEL[m]:9}: {sama}/{n} = {persen(sama / n)}")
    kesamaan.append({"model": m, "keputusan_sama": sama, "n": n, "proporsi": round(sama / n, 4)})

tulis_csv("perilaku_tools_per_run.csv", list(per_run[0]), per_run)
tulis_csv("ringkasan_perilaku_tools.csv", list(ringkasan[0]), ringkasan)
tulis_csv("kesamaan_agen_vs_alur_tetap.csv", list(kesamaan[0]), kesamaan)
print("\nFile: hasil/data/perilaku_tools_per_run.csv, ringkasan_perilaku_tools.csv, kesamaan_agen_vs_alur_tetap.csv")
