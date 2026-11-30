"""05 - Konsistensi bukti numerik (RQ4, bagian yang dihitung kode).

Cakupan RQ4 (Amandemen 1, A1.2): narasi kondisi agen dengan berita (A) pada kedua model.
Setiap angka di narasi dicocokkan dengan keluaran tools yang benar-benar diterima agen pada
run itu (klaim_numerik.periksa_narasi). Teks narasi dan isi berita TIDAK dicetak di log ini.
"Cocok" tidak berarti benar, dan "tidak ditemukan" tidak berarti mengarang (rubrik bagian 6).
"""

from _umum import BANK, MODEL, NAMA_MODEL, kepala, klaim_numerik as kn, muat_run, persen, tanggal_resmi, tulis_csv

kepala("05 - KLAIM NUMERIK (RQ4, konsistensi bukti numerik)")
tanggal = tanggal_resmi()

per_narasi, per_model = [], []
for t in tanggal:
    for b in BANK:
        for m in MODEL:
            r = muat_run(t, b, m, "agen_berita")
            if r["status"] != "valid":
                continue
            p = r["percobaan"][-1]
            keluaran = tuple((str(s.get("tool_name") or ""), "" if s.get("content") is None else str(s["content"]))
                             for s in p["langkah"] if s.get("role") == "tool")
            ks = kn.periksa_narasi(r["keputusan"]["narrative"], keluaran)
            per_model.append((m, ks))
            per_narasi.append({"tanggal": t, "bank": b, "model": m, "klaim": len(ks),
                               "cocok_langsung": sum(k.status == kn.STATUS_LANGSUNG for k in ks),
                               "turunan_sederhana": sum(k.status == kn.STATUS_TURUNAN for k in ks),
                               "tidak_ditemukan": sum(k.status == kn.STATUS_TIDAK for k in ks),
                               "angka_tidak_ditemukan": " | ".join(k.teks for k in ks if k.status == kn.STATUS_TIDAK)})

ring = kn.ringkas(per_model, MODEL)
print(f"Data: narasi valid kondisi A, {tanggal[0]} s.d. {tanggal[-1]}\n")
ringkasan = []
for m in MODEL:
    x = ring[m]
    print(f"{NAMA_MODEL[m]}: {x['n_narasi']} narasi, {x['n_klaim']} klaim angka")
    print(f"   cocok {persen(x['proporsi_cocok'])} (langsung {x['cocok_langsung']}, turunan sederhana {x['turunan_sederhana']}),"
          f" tidak ditemukan {x['tidak_ditemukan']}")
    print(f"   angka tidak ditemukan tersering: {[(a['angka'], a['jumlah']) for a in x['tersering_tidak_ditemukan'][:6]]}")
    ringkasan.append({"model": m, "narasi": x["n_narasi"], "klaim": x["n_klaim"], "cocok_langsung": x["cocok_langsung"],
                      "turunan_sederhana": x["turunan_sederhana"], "tidak_ditemukan": x["tidak_ditemukan"],
                      "proporsi_cocok": round(x["proporsi_cocok"], 4)})

tulis_csv("klaim_numerik_per_narasi.csv", list(per_narasi[0]), per_narasi)
tulis_csv("ringkasan_klaim_numerik.csv", list(ringkasan[0]), ringkasan)
print("\nBerkas: hasil/data/klaim_numerik_per_narasi.csv, hasil/data/ringkasan_klaim_numerik.csv")
