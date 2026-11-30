"""10 - Membuat README.md di akar repo dan daftar transaksi paper trading, otomatis dari file CSV dan log.

Semua angka diambil dari ../hasil/data dan ../hasil/log, bukan diketik tangan, jadi README selalu sama dengan
hasil perhitungan. Metrik kinerja dihitung ulang di sini dari tabel_kasus.csv, dan nilai akhir paper trading
dihitung ulang dari daftar transaksi; README tidak dibuat bila ada yang berbeda. Kalimat yang menyimpulkan
sesuatu dari angka disusun dari data atau dicek dengan assert, jadi kalimatnya ikut gagal bila datanya berubah.
"""

import ast
import csv
import hashlib
import re
import sys
from collections import Counter
from pathlib import Path

sys.dont_write_bytecode = True
V1 = Path(__file__).resolve().parent.parent
AKAR, DATA, LOG = V1.parent, V1 / "hasil" / "data", V1 / "hasil" / "log"
G, D = "v1-sementara/hasil/grafik", "v1-sementara/hasil/data"
TRX_MD = "v1-sementara/hasil/daftar_transaksi_paper_trading.md"
KELAS = ("BUY", "HOLD", "SELL")
TV = "TIDAK VALID"
BANK = ("BBCA", "BBRI", "BMRI", "BBNI")
HZ = (1, 2, 3, 4, 5)
KOMBO = ["Claude A", "Claude B", "Claude C", "DeepSeek A", "DeepSeek B", "DeepSeek C"]
PELAKU = ["Claude A", "DeepSeek A", "Claude B", "DeepSeek B", "Claude C", "DeepSeek C",
          "RSI", "Momentum 5 hari", "Selalu BUY", "Selalu HOLD"]
BASELINE = ["RSI", "Momentum 5 hari", "Selalu BUY", "Selalu HOLD"]
NAMA = {"Claude A": "Claude A (agen + berita)", "Claude B": "Claude B (agen tanpa berita)",
        "Claude C": "Claude C (alur tetap)", "DeepSeek A": "DeepSeek A (agen + berita)",
        "DeepSeek B": "DeepSeek B (agen tanpa berita)", "DeepSeek C": "DeepSeek C (alur tetap)"}
KECIL = {"RSI": "RSI", "Momentum 5 hari": "momentum", "Selalu BUY": "selalu BUY", "Selalu HOLD": "selalu HOLD"}
STRAT = [NAMA.get(p, p) for p in PELAKU]
KODE = {("claude", "agen_berita"): "Claude A", ("claude", "agen_tanpa_berita"): "Claude B",
        ("claude", "alur_tetap"): "Claude C", ("deepseek", "agen_berita"): "DeepSeek A",
        ("deepseek", "agen_tanpa_berita"): "DeepSeek B", ("deepseek", "alur_tetap"): "DeepSeek C"}
PASANGAN = [("H1", "Claude A", "DeepSeek A"), ("H2", "Claude A", "Claude B"), ("H3", "DeepSeek A", "DeepSeek B"),
            ("RQ3", "Claude A", "Claude C"), ("RQ3", "DeepSeek A", "DeepSeek C")]
MODAL, BELI, JUAL = 1_000_000, 0.0015, 0.0025


def baca(nama):
    with open(DATA / nama, encoding="utf-8") as f:
        return list(csv.DictReader(f))


def koma(x, d=3):
    return f"{x:.{d}f}".replace(".", ",").replace("-", "−")


def ribuan(x):
    return f"{x:,.0f}".replace(",", ".")


def rp(x):
    return "Rp" + ribuan(x)


def persen(x, d=1, tanda=False):
    if tanda and round(x, d) == 0:
        return koma(0, d) + "%"
    s = f"{x:+.{d}f}" if tanda else f"{x:.{d}f}"
    return s.replace(".", ",").replace("-", "−") + "%"


def selisih(x, d=3):
    if round(x, d) == 0:
        return koma(0, d)
    return f"{x:+.{d}f}".replace(".", ",").replace("-", "−")


def gabung(xs):
    xs = list(xs)
    if len(xs) == 1:
        return xs[0]
    if len(xs) == 2:
        return f"{xs[0]} dan {xs[1]}"
    return ", ".join(xs[:-1]) + ", dan " + xs[-1]


def naik_turun(x, d=3):
    return "naik" if round(x, d) > 0 else "turun" if round(x, d) < 0 else "tetap"


def lebih(x):
    return "lebih tinggi" if x > 0 else "lebih rendah" if x < 0 else "sama"


def tgl(t):
    bln = {"10": "Okt", "11": "Nov", "12": "Des"}
    return f"{int(t[8:10])} {bln[t[5:7]]}" + (t[10:] if len(t) > 10 else "")


def tabel(kepala, baris, kanan=()):
    garis = ["| " + " | ".join(kepala) + " |",
             "|" + "|".join("---:" if i in kanan else "---" for i in range(len(kepala))) + "|"]
    garis += ["| " + " | ".join(str(s) for s in b) + " |" for b in baris]
    return "\n".join(garis)


def gambar(nama, alt):
    return (f'<picture>\n  <source media="(prefers-color-scheme: dark)" srcset="{G}/{nama}_gelap.svg">\n'
            f'  <img alt="{alt}" src="{G}/{nama}_terang.svg" width="100%">\n</picture>')


def nilai_ret(nilai, modal=MODAL):
    return f"{rp(nilai)} ({persen((nilai / modal - 1) * 100, 2, True)})"


# ================= data =================
kasus_semua = baca("tabel_kasus.csv")
kasus = [r for r in kasus_semua if r["label_T5"] != "menunggu"]
assert all(r[f"label_T{h}"] != "menunggu" for r in kasus for h in HZ)
tanggal_label = sorted({r["tanggal"] for r in kasus})
tanggal_semua = sorted({r["tanggal"] for r in kasus_semua})
ring = {r["nama"]: r for r in baca("ringkasan_kinerja.csv")}
kph = {(r["horizon"], r["nama"]): r for r in baca("kinerja_per_horizon.csv")}
cmh = {(r["horizon"], r["nama"], r["label"]): r for r in baca("confusion_matrix_per_horizon.csv")}
pph = {(r["horizon"], r["kode"], r["kiri"]): r for r in baca("perbandingan_per_horizon.csv")}
ketahanan_h = {r["horizon"]: r for r in baca("ketahanan_horizon.csv")}
ambang = baca("ketahanan_ambang.csv")
tools = baca("perilaku_tools_per_run.csv")
ring_tools = {(r["model"], r["kondisi"]): r for r in baca("ringkasan_perilaku_tools.csv")}
kesamaan = {r["model"]: r for r in baca("kesamaan_agen_vs_alur_tetap.csv")}
u12 = baca("konsistensi_u1_u2.csv")
ring_u12 = {(r["model"], r["kondisi"]): r for r in baca("ringkasan_konsistensi.csv")}
klaim = baca("klaim_numerik_per_narasi.csv")
ring_klaim = {r["model"]: r for r in baca("ringkasan_klaim_numerik.csv")}
token = {(r["model"], r["kondisi"]): r for r in baca("ringkasan_token.csv")}
token_run = baca("token_per_run.csv")
pt1 = {(r["horizon"], r["strategi"]): r for r in baca("paper_trading_horizon_ringkasan.csv")}
trx1 = baca("paper_trading_horizon_transaksi.csv")
pt2 = {r["strategi"]: r for r in baca("paper_trading_ringkasan.csv")}
trx2 = baca("paper_trading_transaksi.csv")
var2 = {r["strategi"]: r for r in baca("paper_trading_varian_hold_keluar.csv")}
min2 = {r["strategi"]: r for r in baca("paper_trading_titik_terendah.csv")}
kurva2 = baca("paper_trading_kurva_harian.csv")
harga = baca("pergerakan_harga_bank.csv")
assert [r["strategi"] for r in baca("paper_trading_ringkasan.csv")] == STRAT


def keputusan(r, p):
    if p in KOMBO:
        return r[p]
    return {"RSI": r["sinyal_rsi"], "Momentum 5 hari": r["sinyal_momentum"], "Selalu BUY": "BUY", "Selalu HOLD": "HOLD"}[p]


def metrik(p, h=5):
    pas = [(r[f"label_T{h}"], keputusan(r, p)) for r in kasus]
    m = {k: Counter(d for kk, d in pas if kk == k) for k in KELAS}
    per = {}
    for k in KELAS:
        tp = m[k][k]
        diputuskan = sum(1 for _, d in pas if d == k)
        dukungan = sum(1 for kk, _ in pas if kk == k)
        pr = tp / diputuskan if diputuskan else 0.0
        rc = tp / dukungan if dukungan else 0.0
        per[k] = {"p": pr, "r": rc, "f1": 2 * pr * rc / (pr + rc) if pr + rc else 0.0}
    benar = sum(1 for k, d in pas if k == d)
    return {"n": len(pas), "benar": benar, "akurasi": benar / len(pas), "macro_f1": sum(per[k]["f1"] for k in KELAS) / 3,
            "per": per, "matriks": m, "sebaran": Counter(d for _, d in pas), "label": Counter(k for k, _ in pas)}


def hitung_pasangan(h, a, b):
    kol = f"label_T{h}"
    kiri = sum(1 for r in kasus if keputusan(r, a) == r[kol] and keputusan(r, b) != r[kol])
    kanan = sum(1 for r in kasus if keputusan(r, a) != r[kol] and keputusan(r, b) == r[kol])
    sama = sum(1 for r in kasus if keputusan(r, a) == keputusan(r, b))
    return kiri, kanan, sama


# Hitung ulang dari tabel_kasus.csv lalu cocokkan dengan hasil skrip 01 dan 04.
MH = {h: {p: metrik(p, h) for p in PELAKU} for h in HZ}
M = MH[5]
for p in PELAKU:
    assert abs(M[p]["akurasi"] - float(ring[p]["akurasi"])) < 1e-4, p
    assert abs(M[p]["macro_f1"] - float(ring[p]["macro_f1"])) < 1e-4, p
    for h in HZ:
        x, r = MH[h][p], kph[(f"T+{h}", p)]
        assert int(r["benar"]) == x["benar"] and abs(float(r["macro_f1"]) - x["macro_f1"]) < 1e-4, (p, h)
        assert abs(float(ketahanan_h[f"T+{h}"][p]) - x["macro_f1"]) < 1e-4, (p, h)
        for k in KELAS:
            for j, kol in (("p", "precision"), ("r", "recall"), ("f1", "f1")):
                assert abs(float(r[f"{kol}_{k.lower()}"]) - x["per"][k][j]) < 1e-4, (p, h, k, j)
            c = cmh[(f"T+{h}", p, k)]
            assert [int(c["keputusan_buy"]), int(c["keputusan_hold"]), int(c["keputusan_sell"]), int(c["tidak_valid"])] \
                == [x["matriks"][k].get(d, 0) for d in (*KELAS, TV)], (p, h, k)
for h in HZ:
    for kode, a, b in PASANGAN:
        r = pph[(f"T+{h}", kode, a)]
        assert r["kanan"] == b
        assert (int(r["hanya_kiri_benar"]), int(r["hanya_kanan_benar"]), int(r["keputusan_sama"])) == hitung_pasangan(h, a, b)
        assert abs(float(r["selisih_macro_f1"]) - (MH[h][a]["macro_f1"] - MH[h][b]["macro_f1"])) < 1e-4
sk = M["Claude A"]["label"]

# Paper trading: nilai akhir dihitung ulang dari daftar transaksi (cara ketiga, setelah dua cara di skrip 07).
for h in HZ:
    for s in STRAT:
        r, gab = pt1[(f"T+{h}", s)], 0.0
        for b in BANK:
            f = 1.0
            daftar = [x for x in trx1 if x["horizon"] == f"T+{h}" and x["strategi"] == s and x["bank"] == b]
            for x in daftar:
                f *= float(x["harga_jual"]) * (1 - JUAL) / (float(x["harga_beli"]) * (1 + BELI))
            assert abs(MODAL * f - int(r[f"nilai_akhir_{b}"])) <= 1 and len(daftar) == int(r[f"transaksi_{b}"]), (h, s, b)
            gab += MODAL * f
        assert abs(gab - int(r["nilai_akhir_gabungan"])) <= 1, (h, s)
for s in STRAT:
    r, gab = pt2[s], 0.0
    for b in BANK:
        f = 1.0
        for x in (x for x in trx2 if x["strategi"] == s and x["bank"] == b):
            f *= float(x["harga_jual"]) * (1 - JUAL) / (float(x["harga_beli"]) * (1 + BELI))
        assert abs(MODAL * f - int(r[f"nilai_akhir_{b}"])) <= 1, (s, b)
        gab += MODAL * f
    assert abs(gab - int(r["nilai_akhir_gabungan"])) <= 1, s
    assert abs(float(kurva2[-1][s]) - int(r["nilai_akhir_gabungan"])) <= 2, s

# Keterangan dari log.
log01 = (LOG / "01_kinerja.txt").read_text(encoding="utf-8")
log03 = (LOG / "03_konsistensi.txt").read_text(encoding="utf-8")
log07 = (LOG / "07_paper_trading.txt").read_text(encoding="utf-8")
commit = re.search(r"Commit repo utama\s*:\s*(\S+)", log01).group(1)
hash_data = re.search(r"Hash data input\s*:\s*(\S+) \((\d+) file", log01)
hash_rumus = {f: re.search(rf"Hash rumus {re.escape(f)}\s*:\s*(\S+)", log01).group(1)
              for f in ("inti.py", "pembanding.py", "klaim_numerik.py")}
waktu_jalan = re.search(r"Dijalankan\s*:\s*(.+?) \(", log01).group(1)
hilang = ast.literal_eval(re.search(r"Tanggal hilang\s*:\s*(\[.*?\])", log01).group(1))
m_u2 = re.search(r"Hari u2 yang sudah berjalan: (\[.*?\]); belum berjalan: (\[.*?\])", log03)
u2_sudah, u2_belum = ast.literal_eval(m_u2.group(1)), ast.literal_eval(m_u2.group(2))
lot = {b: int(v.replace(".", "")) for b, v in re.findall(r"(BBCA|BBRI|BMRI|BBNI): harga buka tertinggi .*? satu lot Rp([\d.]+)", log07)}
assert set(lot) == set(BANK) and all(v < MODAL for v in lot.values())
assert hilang == ["2026-11-06"]


def posisi(metr, h=5):
    """Baseline di bawah kedua agen, di antara keduanya, dan di atas keduanya (kondisi A)."""
    a = (MH[h]["Claude A"][metr], MH[h]["DeepSeek A"][metr])
    urut = sorted(BASELINE, key=lambda b: -MH[h][b][metr])
    return ([KECIL[b] for b in urut if MH[h][b][metr] < min(a)],
            [KECIL[b] for b in urut if min(a) <= MH[h][b][metr] <= max(a)],
            [KECIL[b] for b in urut if MH[h][b][metr] > max(a)])


def kalimat_posisi(metr, h=5):
    bawah, antara, atas = posisi(metr, h)
    if len(atas) == 4:
        return "di bawah keempat baseline"
    if len(bawah) == 4:
        return "di atas keempat baseline"
    bag = []
    if bawah:
        bag.append(f"di atas {gabung(bawah)}")
    if atas:
        bag.append(f"di bawah {gabung(atas)}")
    teks = ", tetapi ".join(bag)
    if antara:
        teks += ("; " if teks else "") + f"{gabung(antara)} berada di antara keduanya"
    return teks


out = []
w = out.append
TOC = "<<DAFTAR_ISI>>"

# ================= kepala =================
w("# Evaluasi Agen ReAct Claude vs DeepSeek pada Sinyal Saham Perbankan BEI\n")
w(f"**Versi 1 (sementara)** · dihitung {waktu_jalan} · data resmi {tgl(tanggal_semua[0])} s.d. {tgl(tanggal_semua[-1])} 2026\n")
w("Repo ini berisi evaluasi sementara skripsi yang membandingkan agen *Reasoning-Acting* (ReAct) berbasis Claude dan "
  "DeepSeek dalam memberi sinyal BUY/HOLD/SELL untuk empat saham bank di Bursa Efek Indonesia (BEI). Semua hasil bisa "
  "dibaca langsung di halaman ini tanpa menjalankan program. Bukti bahwa perhitungannya benar-benar dijalankan ada di "
  "folder log. Halaman ini dibuat otomatis dari file hasil perhitungan oleh skrip `10_readme.py`, jadi angkanya selalu "
  "sama dengan file data.\n")

w("## Info evaluasi\n")
w(tabel(["Keterangan", "Isi"], [
    ["Versi", "v1 sementara. Versi v2 final menyusul setelah label T+5 hari terakhir lengkap (11 Desember 2026)."],
    ["Waktu hitung", waktu_jalan],
    ["Data run resmi", f"{tgl(tanggal_semua[0])} s.d. {tgl(tanggal_semua[-1])} 2026: {len(tanggal_semua)} hari bursa, "
                       f"{len(kasus_semua)} kasus per model per kondisi"],
    ["Hari yang tidak terekam", "6 November 2026 (data harga kosong saat perekaman); tidak diganti, sesuai aturan K4 praregistrasi"],
    ["Data berlabel", f"{tgl(tanggal_label[0])} s.d. {tgl(tanggal_label[-1])} 2026: {len(tanggal_label)} hari bursa, "
                      f"{len(kasus)} kasus per model per kondisi, semuanya sudah punya label T+1 sampai T+5"],
    ["Data yang belum berlabel", f"{len(kasus_semua) - len(kasus)} kasus (23–27 Nov); label T+5-nya lengkap antara 30 Nov dan 4 Des"],
    ["Model", "Claude Sonnet 5 (`anthropic/claude-sonnet-5`) dan DeepSeek V4-Pro (`deepseek/deepseek-v4-pro`), lewat OpenRouter"],
    ["Pengaturan model", "temperature diminta 0, reasoning effort diminta tinggi, batas 10.000 token, batas 17 langkah"],
    ["Kondisi", "A = agen dengan berita (kondisi utama); B = agen tanpa berita; C = alur tetap (non-agentik)"],
    ["Versi prompt dan tools", "`live-prompt-v2` dan `live-alat-v1`. Teksnya sama untuk kedua model. Kondisi A dan B memakai "
                               "prompt sistem yang sama; kondisi C memakai prompt alur tetap dari versi yang sama."],
    ["Emiten", "BBCA, BBRI, BMRI, BBNI"],
    ["Label", "Return harga tutup hari T ke T+h (dibulatkan 4 desimal): BUY bila > +2%, SELL bila < −2%, selain itu HOLD"],
    ["Horizon", "T+5 utama; T+1 s.d. T+4 eksploratif"],
    ["Sumber data", f"Repo penelitian utama (privat), commit `{commit[:7]}`, hanya dibaca"],
    ["Data harga", "Dari snapshot 27 November 2026, belum data harga final"],
]))
w("")
w("> **Catatan sebelum membaca**\n>\n"
  "> 1. Ini **hasil sementara dan deskriptif**. Uji McNemar, koreksi Holm, dan interval kepercayaan belum dihitung. "
  "Hasil resmi dihitung di repo utama sesuai rencana analisis yang ditetapkan sebelum run resmi pertama (praregistrasi "
  "26 Oktober 2026 dan Amandemen 1 tanggal 17 November 2026), memakai data harga final yang diambil sekali setelah "
  "11 Desember 2026.\n"
  "> 2. Hasil sementara ini dilihat pada **30 November 2026**, sebelum pengumpulan data selesai dan sebelum skrip "
  "evaluasi resmi Tahap 2 ditulis. Rencana analisis tidak diubah karena hasil ini.\n"
  "> 3. Data harga diambil dari snapshot 27 November 2026, belum data harga final. Di data harga periode ini tidak "
  "tercatat dividen atau pemecahan saham; pencocokan dengan keterbukaan informasi BEI belum dilakukan.\n"
  "> 4. Simulasi paper trading (bagian 11) berada **di luar rancangan penelitian** dan **bukan saran investasi**.\n")
w("## Daftar isi\n")
w(TOC)
w("")

# ================= 1. RQ dan peta =================
w("## 1. Pertanyaan penelitian dan peta evaluasi\n")
w("Rumusan pertanyaan penelitian (*research question*, RQ) mengikuti pra-proposal Revisi 10:\n")
w(tabel(["RQ", "Pertanyaan", "Sifat analisis"], [
    ["RQ1", "Bagaimana perbedaan kinerja klasifikasi sinyal BUY/HOLD/SELL antara agen ReAct berbasis Claude dan DeepSeek, "
            "dan bagaimana posisi kinerja keduanya terhadap *baseline*?", "Konfirmatori (uji H1) + deskriptif terhadap baseline"],
    ["RQ2", "Bagaimana pengaruh ketersediaan berita terhadap kinerja klasifikasi masing-masing agen?", "Konfirmatori (uji H2 dan H3)"],
    ["RQ3", "Bagaimana pola pemanggilan *tools* setiap agen, dan bagaimana perbedaan keputusannya dengan alur tetap nonagentik "
            "yang membaca *snapshot* yang sama?", "Eksploratif"],
    ["RQ4", "Bagaimana keterlacakan justifikasi keputusan setiap agen terhadap keluaran *tools*?", "Eksploratif"],
]))
w("\nPeta di bawah menunjukkan komponen evaluasi yang direncanakan untuk menjawab setiap RQ.\n")
w("""```text
RENCANA EVALUASI DATA RESMI (26 Okt–4 Des) · label T+5, ambang ±2%
│
├── RQ1 · Claude vs DeepSeek + posisi terhadap baseline           [KONFIRMATORI]
│   ├── Data       kondisi A (agen + berita), run u1
│   ├── Metrik     Macro-F1 (utama), akurasi, recall per kelas,
│   │              confusion matrix
│   ├── Uji        H1: McNemar eksak + koreksi Holm (taraf nyata 0,05)
│   ├── Selisih    akurasi & Macro-F1 + IK 95% (block bootstrap)
│   └── Baseline   RSI, momentum 5 hari, selalu BUY, selalu HOLD
│                  (deskriptif, tanpa uji)
│
├── RQ2 · Pengaruh berita (ablation study)                        [KONFIRMATORI]
│   ├── Data       kondisi A vs B, dihitung per model
│   ├── Metrik     sama dengan RQ1
│   ├── Uji        H2: Claude A vs B · H3: DeepSeek A vs B (McNemar + Holm)
│   ├── Selisih    akurasi & Macro-F1 + IK 95%
│   └── Catatan    B kehilangan berita sekaligus satu pilihan tools
│
├── RQ3 · Perilaku tools + agen vs alur tetap                      [EKSPLORATIF]
│   ├── Perilaku   jumlah, urutan, kata kunci, titik berhenti
│   │              pemanggilan tools (dari trace run agen)
│   ├── Agen vs C  kesamaan keputusan + selisih kinerja + IK 95%
│   ├── Uji        tidak ada, deskriptif
│   └── Catatan    dibaca sebagai beda dua cara kerja (pilih info
│                  sendiri vs dipilihkan), bukan efek otonomi murni
│
├── RQ4 · Keterlacakan justifikasi                                 [EKSPLORATIF]
│   ├── Data       narasi kondisi A, 2 model, maks 240
│   ├── Kode       proporsi angka di narasi yang cocok dengan output tools
│   ├── Juri       GPT-5.6 Sol menilai relevansi & koherensi (skala 1–5)
│   ├── Validasi   25 narasi dinilai manual (buta), kappa ≥ 0,61 + IK 95%
│   └── Uji        tidak ada, deskriptif
│
└── PENDUKUNG (deskriptif, lintas RQ)
    ├── Ketahanan  horizon T+1 s.d. T+4
    │              ambang 1%, 1,5%, 2,5%, dan 3%
    ├── Validitas  konsistensi u1 vs u2 · audit penyedia OpenRouter
    │              tanda ex-dividen / pemecahan saham
    │              jumlah kasus hilang & jawaban tidak valid
    └── Tambahan   biaya token per model & kondisi
                   (tidak dipraregistrasi)
```
""")

# ================= 2. istilah =================
w("## 2. Daftar istilah\n")
w(tabel(["Istilah", "Arti"], [
    ["Agen ReAct", "LLM yang memutuskan sendiri kapan memanggil tools (data harga dan pencarian berita), berapa kali, dan kapan berhenti, sebelum memberi keputusan"],
    ["Alur tetap (non-agentik)", "Data harga dan paling banyak lima berita langsung ditempel ke prompt, lalu model menjawab satu kali tanpa memilih tools"],
    ["Kondisi A / B / C", "A = agen dengan tools harga dan berita; B = agen hanya dengan tools harga; C = alur tetap"],
    ["Tools", "Fungsi yang bisa dipanggil agen: `get_stock_data` (data harga dan indikator) dan `search_news` (pencarian berita)"],
    ["Output tools", "Data yang dikembalikan tools ke agen; di pra-proposal disebut keluaran *tools*"],
    ["Snapshot harian", "File data pasar dan berita yang direkam setiap hari bursa setelah pasar tutup; semua model dan kondisi membaca file yang sama"],
    ["Kasus", "Satu bank pada satu hari bursa"],
    ["Label T+h", "Kelas yang benar menurut perubahan harga tutup dari hari T ke h hari bursa kemudian"],
    ["Horizon", "Jarak hari bursa antara keputusan dan harga yang dipakai untuk menilainya (T+1 s.d. T+5)"],
    ["Ambang ±2%", "Batas return untuk memisahkan BUY (> +2%), SELL (< −2%), dan HOLD (di antaranya)"],
    ["Akurasi", "Proporsi keputusan yang benar"],
    ["Precision", "Dari semua tebakan satu kelas, berapa yang benar"],
    ["Recall", "Dari semua kasus satu kelas, berapa yang berhasil ditebak benar"],
    ["F1", "Gabungan precision dan recall satu kelas (rata-rata harmonik)"],
    ["Macro-F1", "Rata-rata F1 ketiga kelas dengan bobot sama; metrik utama karena jumlah kasus tiap kelas tidak seimbang"],
    ["Confusion matrix", "Tabel silang antara label dan keputusan"],
    ["Baseline", "Pembanding berupa aturan sederhana tanpa LLM"],
    ["Uji McNemar eksak", "Uji untuk dua pihak yang dinilai pada kasus yang sama; yang dihitung adalah kasus yang hanya benar di salah satu sisi"],
    ["Koreksi Holm", "Penyesuaian nilai p karena ada tiga uji konfirmatori sekaligus"],
    ["IK 95% (interval kepercayaan)", "Rentang ketidakpastian dari sebuah selisih"],
    ["Block bootstrap", "Mengambil ulang data per blok lima hari bursa berurutan, karena kasus pada hari berdekatan saling terkait"],
    ["u1 / u2", "Run pertama / run ulang dengan data hari yang sama (untuk uji konsistensi)"],
    ["Praregistrasi", "Rencana analisis yang ditetapkan dan disimpan di Git sebelum run resmi pertama (26 Oktober 2026)"],
    ["Data harga final", "Data harga yang diambil satu kali setelah 11 Desember 2026 dan tidak diubah lagi; dipakai untuk label resmi"],
    ["Ablation study", "Uji dengan mencopot satu komponen; di sini tools berita dicopot (kondisi B)"],
    ["Putaran", "Satu kali agen berhenti untuk memanggil tools (satu atau beberapa sekaligus) sebelum lanjut berpikir"],
    ["Query", "Kata kunci yang ditulis agen saat memanggil `search_news`"],
    ["Klaim numerik", "Setiap angka yang ditulis agen di narasinya"],
    ["Juri LLM", "LLM lain (bukan Claude dan bukan DeepSeek) yang menilai relevansi dan koherensi narasi"],
    ["Cohen's kappa", "Ukuran kecocokan nilai juri dengan nilai manual, setelah memperhitungkan kecocokan karena kebetulan"],
    ["Token", "Satuan teks yang diproses model; dipakai sebagai ukuran biaya"],
    ["Hash SHA-256", "Kode unik sebuah file; berubah bila isi file berubah walau sedikit, jadi bisa dipakai untuk membuktikan file-nya sama"],
    ["Paper trading", "Simulasi jual-beli tanpa uang sungguhan"],
    ["Buy & hold", "Membeli di awal lalu memegang saham sampai akhir periode"],
    ["Simulasi per horizon", "Paper trading yang menjual saham tepat h hari bursa setelah sinyal BUY (bagian 11.2)"],
    ["Simulasi ikut sinyal", "Paper trading yang membeli saat BUY dan baru menjual saat SELL (bagian 11.3)"],
]))
w("")

# ================= 3. ringkasan =================
h1_5 = pph[("T+5", "H1", "Claude A")]
ca, da = M["Claude A"], M["DeepSeek A"]
dAk = {mo: M[f"{mo} A"]["akurasi"] - M[f"{mo} B"]["akurasi"] for mo in ("Claude", "DeepSeek")}
dF1 = {mo: M[f"{mo} A"]["macro_f1"] - M[f"{mo} B"]["macro_f1"] for mo in ("Claude", "DeepSeek")}
assert all(abs(v) < 0.01 for v in dF1.values())       # dasar kalimat "Macro-F1 hampir tidak berubah"
sel_h1 = {h: float(pph[(f"T+{h}", "H1", "Claude A")]["selisih_macro_f1"]) for h in HZ}
assert min(HZ, key=lambda h: abs(sel_h1[h])) == 5     # dasar kalimat "selisih di T+5 paling kecil"
h_maks = max((1, 2, 3, 4), key=lambda h: abs(sel_h1[h]))
assert all(min(HZ, key=lambda h: MH[h][p]["macro_f1"]) == 5 for p in ("Claude A", "DeepSeek A"))
prop_u12 = {m: [float(ring_u12[(m, kd)]["proporsi_sama"]) for kd in ("agen_berita", "agen_tanpa_berita", "alur_tetap")]
            for m in ("claude", "deepseek")}
assert max(prop_u12["deepseek"]) < min(prop_u12["claude"])  # dasar kalimat "DeepSeek lebih sering berubah"
tk = {k: int(token[(m, kd)]["total_rata2"]) for (m, kd), k in KODE.items()}
sel_amb = max(abs(float(r["Claude A"]) - float(r["DeepSeek A"])) for r in ambang)
r5 = {s: float(pt1[("T+5", s)]["return_gabungan_persen"]) for s in STRAT}
r_ikut = {s: float(pt2[s]["return_gabungan_persen"]) for s in STRAT}
bh_ikut = r_ikut["Selalu BUY"]


def rentang_persen(xs):
    lo, hi = min(xs) * 100, max(xs) * 100
    return f"{persen(lo, 0)}–{persen(hi, 0)}" if round(lo) != round(hi) else persen(lo, 0)


w("## 3. Ringkasan temuan sementara per RQ\n")
w(tabel(["Bagian", "Temuan sementara"], [
    ["RQ1", f"Di T+5, kinerja Claude dan DeepSeek hampir sama: Macro-F1 {koma(ca['macro_f1'])} vs {koma(da['macro_f1'])}; "
            f"kasus yang hanya benar di Claude {h1_5['hanya_kiri_benar']}, hanya benar di DeepSeek {h1_5['hanya_kanan_benar']}. "
            f"Pada Macro-F1 keduanya {kalimat_posisi('macro_f1')}. Pada akurasi keduanya {kalimat_posisi('akurasi')}."],
    ["RQ2", f"Di T+5, pengaruh berita kecil: dengan berita, akurasi Claude {naik_turun(dAk['Claude'])} {selisih(dAk['Claude'])} "
            f"dan DeepSeek {naik_turun(dAk['DeepSeek'])} {selisih(dAk['DeepSeek'])}, sedangkan Macro-F1 hampir tidak berubah "
            f"({selisih(dF1['Claude'])} dan {selisih(dF1['DeepSeek'])})."],
    ["RQ3", f"Perilakunya berbeda: DeepSeek memanggil tools {koma(float(ring_tools[('deepseek', 'agen_berita')]['panggilan_rata2']), 2)} "
            f"kali per run, Claude {koma(float(ring_tools[('claude', 'agen_berita')]['panggilan_rata2']), 2)} kali. "
            f"Keputusan agen sama dengan alur tetap pada {persen(float(kesamaan['claude']['proporsi']) * 100)} kasus (Claude) "
            f"dan {persen(float(kesamaan['deepseek']['proporsi']) * 100)} kasus (DeepSeek)."],
    ["RQ4", f"Angka di narasi terlacak ke data: {persen(float(ring_klaim['claude']['proporsi_cocok']) * 100)} (Claude) dan "
            f"{persen(float(ring_klaim['deepseek']['proporsi_cocok']) * 100)} (DeepSeek) cocok dengan output tools."],
    ["Per horizon (eksploratif)", f"Di T+1 sampai T+4, selisih Macro-F1 Claude A dan DeepSeek A lebih besar daripada di T+5; "
                                  f"paling besar di T+{h_maks} ({selisih(sel_h1[h_maks])}, "
                                  f"{'Claude' if sel_h1[h_maks] > 0 else 'DeepSeek'} A lebih tinggi). "
                                  "Macro-F1 kedua agen paling rendah justru di T+5, horizon utama. Posisi terhadap "
                                  f"baseline juga berubah: di T+1 kedua agen {kalimat_posisi('macro_f1', 1)}."],
    ["Pendukung", f"Di semua ambang (1% sampai 3%), selisih Macro-F1 Claude A dan DeepSeek A paling besar {koma(sel_amb)}. "
                  f"Keputusan DeepSeek lebih sering berubah saat dijalankan ulang ({rentang_persen(prop_u12['deepseek'])} sama) "
                  f"dibanding Claude ({rentang_persen(prop_u12['claude'])}). DeepSeek A memakai {koma(tk['DeepSeek A'] / tk['Claude A'], 1)} "
                  "kali token Claude A."],
    ["Di luar RQ", f"Paper trading Rp1 juta per strategi per bank. Simulasi per horizon T+5: DeepSeek A "
                   f"{persen(r5['DeepSeek A (agen + berita)'], 2, True)}, Claude A {persen(r5['Claude A (agen + berita)'], 2, True)}, "
                   f"selalu BUY {persen(r5['Selalu BUY'], 2, True)}. Simulasi ikut sinyal: DeepSeek A "
                   f"{persen(r_ikut['DeepSeek A (agen + berita)'], 2, True)}, buy & hold {persen(bh_ikut, 2, True)}, "
                   f"Claude A {persen(r_ikut['Claude A (agen + berita)'], 2, True)}. Hasilnya sangat bergantung pada aturan simulasi."],
]))
w("")

# ================= 4. status =================
w("## 4. Status evaluasi\n")
inv96 = {k: sum(1 for r in kasus_semua if r[k] == TV) for k in KOMBO}
w(tabel(["No", "Menjawab", "Komponen evaluasi", "Sifat", "Status", "Cakupan data", "Hasil sementara / keterangan"], [
    [1, "RQ1", "Akurasi, Macro-F1, recall per kelas, confusion matrix", "Analisis utama", "Selesai (sementara)", "s.d. 20 Nov (76 kasus)", f"Macro-F1 T+5: Claude {koma(ca['macro_f1'])}; DeepSeek {koma(da['macro_f1'])}"],
    [2, "RQ1", "Perbandingan dengan empat baseline", "Analisis utama", "Selesai (sementara)", "s.d. 20 Nov (76 kasus)", f"Macro-F1 T+5: momentum {koma(M['Momentum 5 hari']['macro_f1'])}; selalu BUY {koma(M['Selalu BUY']['macro_f1'])}; selalu HOLD {koma(M['Selalu HOLD']['macro_f1'])}; RSI {koma(M['RSI']['macro_f1'])}"],
    [3, "RQ1", "Uji H1: McNemar eksak dan koreksi Holm", "Konfirmatori", "Belum", "–", "Menunggu data lengkap dan skrip evaluasi resmi"],
    [4, "RQ1", "Besar selisih Claude–DeepSeek dan IK 95%", "Analisis utama", "Sebagian", "s.d. 20 Nov (76 kasus)", f"Selisih Macro-F1 T+5 {selisih(float(h1_5['selisih_macro_f1']))}; IK belum dihitung"],
    [5, "RQ2", "Selisih kinerja kondisi A dan B per model", "Analisis utama", "Selesai (sementara)", "s.d. 20 Nov (76 kasus)", "Lihat bagian 6"],
    [6, "RQ2", "Uji H2 dan H3: McNemar eksak dan koreksi Holm", "Konfirmatori", "Belum", "–", "Menunggu data lengkap dan skrip evaluasi resmi"],
    [7, "RQ2", "IK 95% selisih kondisi A dan B", "Analisis utama", "Belum", "–", "Menunggu data lengkap dan skrip evaluasi resmi"],
    [8, "RQ3", "Pola pemanggilan tools (jumlah, urutan, kata kunci, titik berhenti)", "Eksploratif", "Selesai (sementara)", "s.d. 27 Nov (96 kasus)", "Lihat bagian 7"],
    [9, "RQ3", "Kesamaan keputusan agen (A) dan alur tetap (C)", "Eksploratif", "Selesai (sementara)", "s.d. 27 Nov (96 kasus)", f"Claude {persen(float(kesamaan['claude']['proporsi']) * 100)}; DeepSeek {persen(float(kesamaan['deepseek']['proporsi']) * 100)}"],
    [10, "RQ3", "Selisih kinerja agen (A) dan alur tetap (C) dengan IK 95%", "Eksploratif", "Sebagian", "s.d. 20 Nov (76 kasus)", "Selisih sudah; IK belum dihitung"],
    [11, "RQ4", "Konsistensi bukti numerik (klaim numerik)", "Eksploratif", "Selesai (sementara)", "s.d. 27 Nov", f"Cocok: Claude {persen(float(ring_klaim['claude']['proporsi_cocok']) * 100)}; DeepSeek {persen(float(ring_klaim['deepseek']['proporsi_cocok']) * 100)}"],
    [12, "RQ4", "Skor relevansi dan koherensi oleh juri LLM", "Eksploratif", "Belum", "–", "Menunggu data lengkap; perlu memanggil API juri"],
    [13, "RQ4", "Validasi juri: 25 narasi, Cohen's kappa ≥ 0,61 dan IK 95%", "Eksploratif", "Belum", "–", "Sampel diundi dari seluruh data resmi dan dinilai manual oleh peneliti"],
    [14, "Pendukung", "Kinerja lengkap per horizon T+1 s.d. T+4", "Eksploratif", "Selesai (sementara)", "s.d. 20 Nov (76 kasus)", "Lihat bagian 9"],
    [15, "Pendukung", "Uji kepekaan ambang 1%; 1,5%; 2,5%; 3%", "Eksploratif", "Sebagian", "s.d. 20 Nov (76 kasus)", "Baseline momentum belum, karena aturan ambangnya belum ditetapkan"],
    [16, "Pendukung", "Konsistensi u1 dan u2", "Eksploratif", "Sebagian", f"{len(u2_sudah)} dari {len(u2_sudah) + len(u2_belum)} hari u2",
     f"Hari u2 {gabung(tgl(t) for t in u2_belum)} belum berjalan" if u2_belum else "Semua hari u2 sudah berjalan"],
    [17, "Pendukung", "Audit penyedia OpenRouter", "Eksploratif", "Belum", "–", "Perlu API key OpenRouter; dijalankan dari perangkat peneliti"],
    [18, "Pendukung", "Kasus hilang dan jawaban tidak valid", "Kontrol kualitas data", "Selesai (sementara)", "s.d. 27 Nov (96 kasus)", f"6 Nov tidak terekam; {sum(inv96.values())} jawaban tidak valid dari {len(kasus_semua) * 6} run"],
    [19, "Pendukung", "Penandaan ex-dividen dan pemecahan saham", "Kontrol kualitas data", "Sebagian", "Data harga s.d. 27 Nov", "Tidak tercatat di data harga; belum dicocokkan dengan keterbukaan informasi BEI"],
    [20, "Tambahan", "Biaya pemanggilan model (jumlah token)", "Tambahan, tidak dipraregistrasi", "Sebagian", "s.d. 27 Nov (96 kasus)", "Jumlah token sudah; konversi ke rupiah belum"],
], kanan=(0,)))
w("")

# ================= 5. RQ1 =================
KEP_KINERJA = ["Agen / baseline", "Benar", "Akurasi", "Macro-F1", "Recall BUY", "Recall HOLD", "Recall SELL",
               "Keputusan BUY / HOLD / SELL / tidak valid"]


def baris_kinerja(p, h=5):
    x = MH[h][p]
    s = x["sebaran"]
    return [NAMA.get(p, p), f"{x['benar']} dari {x['n']}", koma(x["akurasi"]), f"**{koma(x['macro_f1'])}**",
            koma(x["per"]["BUY"]["r"], 2), koma(x["per"]["HOLD"]["r"], 2), koma(x["per"]["SELL"]["r"], 2),
            f"{s.get('BUY', 0)} / {s.get('HOLD', 0)} / {s.get('SELL', 0)} / {s.get(TV, 0)}"]


def matriks_md(p, h=5):
    m, lab = MH[h][p]["matriks"], MH[h][p]["label"]
    baris = [[f"Label {k} ({lab[k]})"] + [m[k].get(d, 0) for d in (*KELAS, TV)] for k in KELAS]
    return tabel([NAMA.get(p, p), "Diputuskan BUY", "Diputuskan HOLD", "Diputuskan SELL", "Tidak valid"], baris,
                 kanan=(1, 2, 3, 4))


def pasangan_md(kode_list, h=5):
    baris = []
    for kode, a, b in PASANGAN:
        if kode in kode_list:
            r = pph[(f"T+{h}", kode, a)]
            baris.append([kode, f"{a} vs {b}", selisih(float(r["selisih_akurasi"])), selisih(float(r["selisih_macro_f1"])),
                          r["hanya_kiri_benar"], r["hanya_kanan_benar"], f"{r['keputusan_sama']} dari {r['n']}"])
    return tabel(["Kode", "Perbandingan (kiri vs kanan)", "Selisih akurasi", "Selisih Macro-F1", "Hanya kiri benar",
                  "Hanya kanan benar", "Keputusan sama"], baris, kanan=(2, 3, 4, 5, 6))


w("## 5. Evaluasi RQ1: kinerja Claude vs DeepSeek dan posisinya terhadap baseline\n")
w("> **RQ1.** Bagaimana perbedaan kinerja klasifikasi sinyal BUY/HOLD/SELL antara agen ReAct berbasis Claude dan DeepSeek, "
  "dan bagaimana posisi kinerja keduanya terhadap *baseline*?\n")
w("### 5.1 Data dan aturan penilaian (RQ1)\n")
w(f"- Kasus yang dinilai: {len(kasus)} per model ({tgl(tanggal_label[0])} s.d. {tgl(tanggal_label[-1])} 2026, {len(tanggal_label)} "
  "hari bursa), kondisi A, run pertama (u1), horizon T+5 dan ambang ±2%.")
assert sk["BUY"] * 2 == len(kasus)
w(f"- Distribusi label T+5: **BUY {sk['BUY']}, HOLD {sk['HOLD']}, SELL {sk['SELL']}**. Separuh kasus naik lebih dari 2%.")
w("- Jawaban tidak valid dihitung sebagai keputusan salah, tidak dibuang, dan tidak diubah menjadi HOLD.")
w("- Semua run dijawab oleh model yang diminta (dicek di skrip 01).")
w("- Empat baseline dinilai pada kasus yang sama:")
w("  - **RSI**: BUY bila RSI-14 < 30, SELL bila RSI-14 > 70, selain itu HOLD. Nilai RSI-14 diambil dari snapshot hari itu, "
  "sama dengan yang diterima agen.")
w("  - **Momentum 5 hari**: perubahan harga tutup dari T−5 ke T; BUY bila > +2%, SELL bila < −2%, selain itu HOLD.")
w("  - **Selalu BUY** dan **selalu HOLD**: menjawab kelas yang sama untuk semua kasus.")
w("- Hasil di horizon T+1 sampai T+4 (eksploratif) ada di bagian 9.\n")
w("### 5.2 Grafik Macro-F1 kondisi A dan baseline (RQ1)\n")
w(gambar("macro_f1_t5", "Grafik batang Macro-F1 horizon T+5 untuk agen kondisi A dan empat baseline") + "\n")
w("### 5.3 Tabel kinerja kondisi A dan baseline (RQ1)\n")
w(tabel(KEP_KINERJA, [baris_kinerja(p) for p in ("Claude A", "DeepSeek A", *BASELINE)], kanan=(2, 3, 4, 5, 6)))
w("\nPrecision, recall, dan F1 setiap kelas untuk semua agen dan baseline ada di bagian 9.6.\n")
w("### 5.4 Perbandingan berpasangan H1: Claude A vs DeepSeek A (RQ1)\n")
w(pasangan_md(["H1"]))
w("\n\"Hanya kiri benar\" dan \"hanya kanan benar\" adalah kasus yang hasilnya berbeda. Dua angka inilah yang nanti dipakai "
  "uji McNemar eksak. Uji, koreksi Holm, dan IK 95% belum dihitung pada versi ini.\n")
w("### 5.5 Confusion matrix kondisi A (RQ1)\n")
w(matriks_md("Claude A") + "\n")
w(matriks_md("DeepSeek A") + "\n")
w("### 5.6 Confusion matrix baseline (RQ1)\n")
for b in BASELINE:
    w(matriks_md(b) + "\n")
w("### 5.7 Catatan hasil sementara RQ1\n")
w(f"- Selisih Claude A dan DeepSeek A kecil: akurasi {selisih(float(h1_5['selisih_akurasi']))}, Macro-F1 "
  f"{selisih(float(h1_5['selisih_macro_f1']))}. Kasus yang hanya benar di Claude A ada {h1_5['hanya_kiri_benar']}, yang hanya "
  f"benar di DeepSeek A ada {h1_5['hanya_kanan_benar']}.")
w(f"- Dari {sk['BUY']} kasus berlabel BUY, Claude A menjawab HOLD pada {ca['matriks']['BUY']['HOLD']} kasus dan DeepSeek A "
  f"pada {da['matriks']['BUY']['HOLD']} kasus.")
w(f"- Kasus berlabel SELL yang tertebak benar: Claude A {ca['matriks']['SELL']['SELL']} dari {sk['SELL']}, DeepSeek A "
  f"{da['matriks']['SELL']['SELL']} dari {sk['SELL']}.")
w(f"- Pada Macro-F1 kedua agen {kalimat_posisi('macro_f1')}. Pada akurasi keduanya {kalimat_posisi('akurasi')}.")
w(f"- Contoh mengapa Macro-F1 dipakai sebagai metrik utama: akurasi selalu BUY {koma(M['Selalu BUY']['akurasi'])} karena "
  f"separuh label T+5 adalah BUY, padahal aturan ini tidak pernah menebak HOLD atau SELL; Macro-F1-nya hanya "
  f"{koma(M['Selalu BUY']['macro_f1'])}.")
w("- Perbandingan dengan baseline hanya deskriptif, jadi tidak bisa disebut lebih baik atau lebih buruk secara bermakna.\n")

# ================= 6. RQ2 =================
w("## 6. Evaluasi RQ2: pengaruh ketersediaan berita\n")
w("> **RQ2.** Bagaimana pengaruh ketersediaan berita terhadap kinerja klasifikasi masing-masing agen?\n")
w("### 6.1 Rancangan (RQ2)\n")
w(f"- Kondisi A (agen dengan berita) dibandingkan dengan kondisi B (agen tanpa tools berita) untuk setiap model, pada "
  f"{len(kasus)} kasus yang sama di horizon T+5. Ini *ablation study* terhadap tools berita.")
w("- Kondisi B memakai prompt yang sama persis. Selain tidak menerima berita, agen di kondisi B juga kehilangan satu pilihan "
  "tindakan, jadi selisihnya tidak hanya mencerminkan isi berita.\n")
w("### 6.2 Tabel kinerja kondisi A dan B (RQ2)\n")
w(tabel(KEP_KINERJA, [baris_kinerja(p) for p in ("Claude A", "Claude B", "DeepSeek A", "DeepSeek B")], kanan=(2, 3, 4, 5, 6)))
w("\n### 6.3 Perbandingan berpasangan H2 dan H3 (RQ2)\n")
w(pasangan_md(["H2", "H3"]))
w("\n### 6.4 Confusion matrix kondisi B (RQ2)\n")
w(matriks_md("Claude B") + "\n")
w(matriks_md("DeepSeek B") + "\n")
w("### 6.5 Catatan hasil sementara RQ2\n")
w(f"- Dengan berita, akurasi Claude {naik_turun(dAk['Claude'])} {selisih(dAk['Claude'])} dan DeepSeek "
  f"{naik_turun(dAk['DeepSeek'])} {selisih(dAk['DeepSeek'])}, sedangkan Macro-F1 hampir tidak berubah (Claude "
  f"{selisih(dF1['Claude'])}, DeepSeek {selisih(dF1['DeepSeek'])}).")
tv_db = M["DeepSeek B"]["sebaran"].get(TV, 0)
if tv_db and M["DeepSeek B"]["akurasi"] < M["DeepSeek A"]["akurasi"]:
    w(f"- Sebagian rendahnya akurasi DeepSeek B berasal dari {tv_db} jawaban tidak valid, yang dihitung salah.")
w(f"- Jawaban SELL: Claude {M['Claude A']['sebaran'].get('SELL', 0)} (A) dan {M['Claude B']['sebaran'].get('SELL', 0)} (B); "
  f"DeepSeek {M['DeepSeek A']['sebaran'].get('SELL', 0)} (A) dan {M['DeepSeek B']['sebaran'].get('SELL', 0)} (B). "
  f"SELL yang tertebak benar: Claude {M['Claude A']['matriks']['SELL']['SELL']} (A) dan {M['Claude B']['matriks']['SELL']['SELL']} (B); "
  f"DeepSeek {M['DeepSeek A']['matriks']['SELL']['SELL']} (A) dan {M['DeepSeek B']['matriks']['SELL']['SELL']} (B).\n")

# ================= 7. RQ3 =================
w("## 7. Evaluasi RQ3: perilaku tools dan perbandingan dengan alur tetap\n")
w("> **RQ3.** Bagaimana pola pemanggilan *tools* setiap agen, dan bagaimana perbedaan keputusannya dengan alur tetap "
  "nonagentik yang membaca *snapshot* yang sama?\n")
w("### 7.1 Ringkasan pemanggilan tools (RQ3)\n")
w("Data: semua run resmi sampai 27 Nov (96 run per model per kondisi), dibaca dari percobaan yang jawabannya disimpan. "
  "Putaran = berapa kali agen berhenti untuk memanggil tools sebelum menjawab.\n")
URUT_AGEN = [(("claude", "agen_berita"), "Claude A"), (("deepseek", "agen_berita"), "DeepSeek A"),
             (("claude", "agen_tanpa_berita"), "Claude B"), (("deepseek", "agen_tanpa_berita"), "DeepSeek B")]
baris = []
for (m, kd), lab in URUT_AGEN:
    r = ring_tools[(m, kd)]
    tot = [int(x["panggilan_alat"]) for x in tools if x["model"] == m and x["kondisi"] == kd]
    baris.append([NAMA[lab], r["run"], koma(float(r["panggilan_rata2"]), 2), f"{min(tot)}–{max(tot)}",
                  koma(float(r["get_stock_data_rata2"]), 2), koma(float(r["search_news_rata2"]), 2),
                  koma(float(r["putaran_rata2"]), 2), r["kueri_unik"] or "–",
                  koma(float(r["kata_per_kueri"]), 1) if r["kata_per_kueri"] else "–", r["batas_langkah_tercapai"], r["run_diulang"]])
w(tabel(["Kombinasi", "Run", "Panggilan tools per run", "Rentang", "get_stock_data per run", "search_news per run",
         "Putaran per run", "Query unik", "Kata per query", "Mencapai batas langkah", "Run yang diulang"], baris,
        kanan=tuple(range(1, 11))))
w("\nRun yang diulang = jawaban percobaan pertama tidak valid, jadi dijalankan ulang satu kali dengan input yang sama.\n")
w("### 7.2 Pola urutan pemanggilan (RQ3)\n")
w("G = get_stock_data, N = search_news, tanda + = dipanggil bersamaan dalam satu putaran, tanda → = putaran berikutnya.\n")
baris = []
for (m, kd), lab in URUT_AGEN:
    for p, n in Counter(x["pola"] for x in tools if x["model"] == m and x["kondisi"] == kd).most_common():
        baris.append([NAMA[lab], f"`{p}`", n])
w(tabel(["Kombinasi", "Pola", "Jumlah run"], baris, kanan=(2,)))
w("\n### 7.3 Titik berhenti: distribusi jumlah putaran (RQ3)\n")
semua_putaran = sorted({int(x["putaran"]) for x in tools})
baris = []
for (m, kd), lab in URUT_AGEN:
    c = Counter(int(x["putaran"]) for x in tools if x["model"] == m and x["kondisi"] == kd)
    baris.append([NAMA[lab]] + [c.get(k, 0) for k in semua_putaran])
w(tabel(["Kombinasi"] + [f"{k} putaran" for k in semua_putaran], baris, kanan=tuple(range(1, len(semua_putaran) + 1))))
w("\n### 7.4 Query pencarian berita (RQ3)\n")
for m, lab in (("claude", "Claude A"), ("deepseek", "DeepSeek A")):
    q = Counter(s.strip() for x in tools if x["model"] == m and x["kondisi"] == "agen_berita"
                for s in x["kueri_search_news"].split("|") if s.strip())
    w(f"**{NAMA[lab]}**: {sum(q.values())} pencarian, {len(q)} query unik. Lima belas query terbanyak:\n")
    w(tabel(["Query", "Jumlah"], [[f"`{k}`", n] for k, n in q.most_common(15)], kanan=(1,)))
    sisa = q.most_common()[15:]
    if sisa:
        w(f"\nQuery lainnya ({len(sisa)} query): " + ", ".join(f"`{k}` ({n})" for k, n in sisa) + ".")
    w("")
w("### 7.5 Agen (A) dibandingkan alur tetap (C) (RQ3)\n")
w(f"**Kesamaan keputusan** (semua 96 kasus, tanpa label): Claude {kesamaan['claude']['keputusan_sama']} dari "
  f"{kesamaan['claude']['n']} ({persen(float(kesamaan['claude']['proporsi']) * 100)}), DeepSeek "
  f"{kesamaan['deepseek']['keputusan_sama']} dari {kesamaan['deepseek']['n']} ({persen(float(kesamaan['deepseek']['proporsi']) * 100)}).\n")
w(f"**Kinerja** ({len(kasus)} kasus berlabel, horizon T+5):\n")
w(tabel(KEP_KINERJA, [baris_kinerja(p) for p in ("Claude A", "Claude C", "DeepSeek A", "DeepSeek C")], kanan=(2, 3, 4, 5, 6)))
w("")
w(pasangan_md(["RQ3"]))
w("")
w(matriks_md("Claude C") + "\n")
w(matriks_md("DeepSeek C") + "\n")
w("### 7.6 Catatan hasil sementara RQ3\n")
ca_runs = [x for x in tools if x["model"] == "claude" and x["kondisi"] == "agen_berita"]
n_gn = sum(1 for x in ca_runs if x["pola"] == "G+N")
rt = ring_tools
w(f"- Claude A memanggil get_stock_data dan search_news sekaligus dalam satu putaran lalu langsung menjawab pada {n_gn} dari "
  f"{len(ca_runs)} run (pola `G+N`). Cara kerja ini mirip alur tetap, dan keputusan Claude A memang sama dengan alur tetap pada "
  f"{persen(float(kesamaan['claude']['proporsi']) * 100)} kasus.")
w(f"- DeepSeek A rata-rata memakai {koma(float(rt[('deepseek', 'agen_berita')]['putaran_rata2']), 2)} putaran dan "
  f"{koma(float(rt[('deepseek', 'agen_berita')]['search_news_rata2']), 2)} pencarian berita per run (Claude A: "
  f"{koma(float(rt[('claude', 'agen_berita')]['putaran_rata2']), 2)} dan {koma(float(rt[('claude', 'agen_berita')]['search_news_rata2']), 2)}), "
  f"dengan {rt[('deepseek', 'agen_berita')]['kueri_unik']} query unik (Claude A: {rt[('claude', 'agen_berita')]['kueri_unik']}) dan "
  f"rata-rata {koma(float(rt[('deepseek', 'agen_berita')]['kata_per_kueri']), 1)} kata per query (Claude A: "
  f"{koma(float(rt[('claude', 'agen_berita')]['kata_per_kueri']), 1)}).")
db_runs = [x for x in tools if x["model"] == "deepseek" and x["kondisi"] == "agen_tanpa_berita"]
db_ulang = [x for x in db_runs if int(x["get_stock_data"]) > 1]
db_batas = [x for x in db_runs if x["batas_langkah_tercapai"] == "True"]
if db_batas:
    st_batas = Counter("valid" if x["status"] == "valid" else "tidak valid" for x in db_batas)
    akhir = (f"semuanya berakhir {next(iter(st_batas))}" if len(st_batas) == 1
             else "status akhirnya " + gabung(f"{n} {s}" for s, n in st_batas.most_common()))
    w(f"- Di kondisi B, DeepSeek memanggil get_stock_data lebih dari sekali pada {len(db_ulang)} dari {len(db_runs)} run. "
      f"Ada {len(db_batas)} run yang berhenti karena mencapai batas langkah setelah "
      f"{gabung(sorted({x['get_stock_data'] for x in db_batas}))} kali memanggil get_stock_data, dan {akhir}.")
rq3 = {mo: pph[("T+5", "RQ3", f"{mo} A")] for mo in ("Claude", "DeepSeek")}
w("- Di T+5, " + "; ".join(
    f"{mo} A {lebih(float(rq3[mo]['selisih_macro_f1']))} dari {mo} C pada Macro-F1 ({selisih(float(rq3[mo]['selisih_macro_f1']))}) "
    f"dan {lebih(float(rq3[mo]['selisih_akurasi']))} pada akurasi ({selisih(float(rq3[mo]['selisih_akurasi']))})"
    for mo in ("Claude", "DeepSeek")) + ". Hasil ini dibaca sebagai perbedaan dua cara kerja (memilih informasi sendiri vs "
    "menerima informasi yang dipilihkan), bukan efek otonomi murni. IK 95% belum dihitung.\n")

# ================= 8. RQ4 =================
w("## 8. Evaluasi RQ4: keterlacakan justifikasi terhadap keluaran tools\n")
w("> **RQ4.** Bagaimana keterlacakan justifikasi keputusan setiap agen terhadap keluaran *tools*?\n")
w("### 8.1 Cara hitung (RQ4)\n")
w("- Cakupan: narasi kondisi A pada kedua model (Amandemen 1, A1.2). Versi ini memakai narasi yang valid sampai 27 Nov.")
w("- Setiap angka yang ditulis dengan digit dihitung sebagai satu klaim, kecuali penunjuk waktu, nomor urut, dan angka yang "
  "menjadi bagian nama indikator (misalnya RSI-14).")
w("- Klaim dinyatakan **cocok langsung** bila sama dengan nilai di output tools sesuai jumlah desimal yang ditulis, **turunan "
  "sederhana** bila sama dengan selisih atau rasio dua nilai dari output yang sama, dan **tidak ditemukan** bila tidak keduanya.")
w("- \"Cocok\" tidak berarti penalarannya benar, dan \"tidak ditemukan\" tidak berarti agen mengarang.\n")
w("### 8.2 Hasil klaim numerik (RQ4)\n")
baris = []
for m, lab in (("claude", "Claude"), ("deepseek", "DeepSeek")):
    r = ring_klaim[m]
    baris.append([lab, r["narasi"], ribuan(int(r["klaim"])), ribuan(int(r["cocok_langsung"])), r["turunan_sederhana"],
                  r["tidak_ditemukan"], persen(float(r["proporsi_cocok"]) * 100)])
w(tabel(["Model", "Narasi", "Klaim angka", "Cocok langsung", "Turunan sederhana", "Tidak ditemukan", "Proporsi cocok"], baris,
        kanan=(1, 2, 3, 4, 5, 6)))
w("\nProporsi cocok = (cocok langsung + turunan sederhana) / klaim angka.\n")
for m in ("claude", "deepseek"):
    r = ring_klaim[m]
    assert abs((int(r["cocok_langsung"]) + int(r["turunan_sederhana"])) / int(r["klaim"]) - float(r["proporsi_cocok"])) < 1e-4
w("### 8.3 Angka yang tidak ditemukan (RQ4)\n")
tak = {}
for m, lab in (("claude", "Claude"), ("deepseek", "DeepSeek")):
    tak[m] = Counter(a.strip() for r in klaim if r["model"] == m for a in r["angka_tidak_ditemukan"].split("|") if a.strip())
    w(f"**{lab}** ({sum(tak[m].values())} angka): " + ", ".join(f"`{a}` ({n})" for a, n in tak[m].most_common()) + "\n")
assert all(tak[m]["70"] > 0 for m in tak) and tak["claude"]["4491"] > 0 and tak["claude"]["5634"] > 0
w("Angka 70 adalah batas overbought RSI yang umum dipakai. Angka ini tidak ada di output tools maupun di prompt, jadi berasal "
  "dari pengetahuan umum model. Ada juga level harga yang ditulis dengan memotong desimal, bukan membulatkan; contohnya level "
  "SL 4.491,86 dan TP 5.634,65 (BBCA, snapshot 27 Okt) ditulis 4491 dan 5634.\n")
w("### 8.4 Bagian RQ4 yang belum dikerjakan\n")
w("- Relevansi dan koherensi narasi dinilai pada skala 1–5 oleh juri LLM GPT-5.6 Sol (bukan Claude dan bukan DeepSeek), "
  "temperature 0.")
w("- Penilaian juri divalidasi dengan 25 narasi yang diundi (seed 42) dari seluruh data resmi dan dinilai manual secara buta "
  "oleh peneliti, memakai Cohen's kappa dengan ambang κ ≥ 0,61 dan IK 95% bootstrap persentil (Amandemen 1, A1.3).")
w("- Bagian ini menunggu data lengkap, karena sampel validasinya harus diundi dari seluruh data resmi.\n")

# ================= 9. per horizon =================
w("## 9. Hasil per horizon T+1 s.d. T+5 (mendukung RQ1, RQ2, dan RQ3)\n")
w("### 9.1 Cara membaca hasil per horizon\n")
w(f"- Semua horizon memakai {len(kasus)} kasus yang sama ({tgl(tanggal_label[0])} s.d. {tgl(tanggal_label[-1])} 2026), jadi "
  "hasil antarhorizon bisa dibandingkan langsung.")
w("- Keputusan agen dan baseline tidak berubah antarhorizon; yang berubah hanya labelnya, yaitu perubahan harga tutup dari T "
  "ke T+h dengan ambang ±2% yang sama.")
w("- **T+5 adalah horizon utama** (sama dengan bagian 5–7). T+1 sampai T+4 hanya eksploratif dan tidak dipakai untuk mengganti "
  "horizon utama.")
w("- Rincian setiap horizon: T+5 lebih dulu (9.6), lalu T+1 sampai T+4 (9.7–9.10).\n")
w("### 9.2 Distribusi label per horizon\n")
lb = {h: MH[h]["Claude A"]["label"] for h in HZ}
w(tabel(["Horizon", "Label BUY", "Label HOLD", "Label SELL", "Total"],
        [[f"T+{h}{' (utama)' if h == 5 else ''}", lb[h]["BUY"], lb[h]["HOLD"], lb[h]["SELL"], len(kasus)] for h in HZ],
        kanan=(1, 2, 3, 4)))
w(f"\nLabel BUY bertambah dari {lb[1]['BUY']} di T+1 menjadi {lb[5]['BUY']} di T+5, sedangkan label HOLD berkurang dari "
  f"{lb[1]['HOLD']} menjadi {lb[5]['HOLD']}. Karena itu akurasi selalu HOLD tinggi di T+1 ({koma(MH[1]['Selalu HOLD']['akurasi'])}) "
  f"tetapi Macro-F1-nya rendah ({koma(MH[1]['Selalu HOLD']['macro_f1'])}).\n")
w("### 9.3 Macro-F1 per horizon\n")
w(gambar("profil_horizon", "Grafik garis Macro-F1 dari T+1 sampai T+5 untuk Claude A, DeepSeek A, dan momentum 5 hari") + "\n")
w(tabel(["Agen / baseline", "T+1", "T+2", "T+3", "T+4", "T+5 (utama)", "Tertinggi di"],
        [[NAMA.get(p, p)] + [koma(MH[h][p]["macro_f1"]) for h in HZ]
         + [f"T+{max(HZ, key=lambda h: MH[h][p]['macro_f1'])}"] for p in PELAKU], kanan=(1, 2, 3, 4, 5)))
w("\n### 9.4 Akurasi per horizon\n")
w(tabel(["Agen / baseline", "T+1", "T+2", "T+3", "T+4", "T+5 (utama)", "Tertinggi di"],
        [[NAMA.get(p, p)] + [koma(MH[h][p]["akurasi"]) for h in HZ]
         + [f"T+{max(HZ, key=lambda h: MH[h][p]['akurasi'])}"] for p in PELAKU], kanan=(1, 2, 3, 4, 5)))
w("\n### 9.5 Perbandingan berpasangan dan posisi terhadap baseline per horizon\n")
w("**Selisih Macro-F1** (kiri − kanan):\n")
w(tabel(["Kode", "Perbandingan", "T+1", "T+2", "T+3", "T+4", "T+5 (utama)"],
        [[kode, f"{a} vs {b}"] + [selisih(float(pph[("T+" + str(h), kode, a)]["selisih_macro_f1"])) for h in HZ]
         for kode, a, b in PASANGAN], kanan=(2, 3, 4, 5, 6)))
w("\n**Selisih akurasi** (kiri − kanan):\n")
w(tabel(["Kode", "Perbandingan", "T+1", "T+2", "T+3", "T+4", "T+5 (utama)"],
        [[kode, f"{a} vs {b}"] + [selisih(float(pph[("T+" + str(h), kode, a)]["selisih_akurasi"])) for h in HZ]
         for kode, a, b in PASANGAN], kanan=(2, 3, 4, 5, 6)))
w("\n**Kasus yang hanya benar di kiri / hanya benar di kanan**:\n")
w(tabel(["Kode", "Perbandingan", "T+1", "T+2", "T+3", "T+4", "T+5 (utama)"],
        [[kode, f"{a} vs {b}"] + [pph[("T+" + str(h), kode, a)]["hanya_kiri_benar"] + " / "
                                  + pph[("T+" + str(h), kode, a)]["hanya_kanan_benar"] for h in HZ]
         for kode, a, b in PASANGAN], kanan=(2, 3, 4, 5, 6)))
w("\n**Posisi Claude A dan DeepSeek A terhadap baseline (Macro-F1)**:\n")
baris = []
for h in HZ:
    bawah, antara, atas = posisi("macro_f1", h)
    baris.append([f"T+{h}{' (utama)' if h == 5 else ''}", gabung(bawah) if bawah else "–", gabung(antara) if antara else "–",
                  gabung(atas) if atas else "–"])
w(tabel(["Horizon", "Baseline di bawah kedua agen", "Baseline di antara kedua agen", "Baseline di atas kedua agen"], baris))
w("")


def rinci_horizon(h, nomor):
    w(f"### 9.{nomor} Horizon T+{h} ({'utama' if h == 5 else 'eksploratif'})\n")
    lab = MH[h]["Claude A"]["label"]
    w(f"Distribusi label T+{h}: BUY {lab['BUY']}, HOLD {lab['HOLD']}, SELL {lab['SELL']} ({len(kasus)} kasus). Distribusi "
      "keputusan sama dengan tabel di bagian 5.3 dan 6.2, karena keputusan tidak bergantung pada horizon.\n")
    w(f"#### Kinerja semua agen dan baseline di T+{h}\n")
    baris = []
    for p in PELAKU:
        x = MH[h][p]
        baris.append([NAMA.get(p, p), f"{x['benar']} dari {x['n']}", koma(x["akurasi"]), f"**{koma(x['macro_f1'])}**"]
                     + [koma(x["per"][k][j], 2) for k in KELAS for j in ("p", "r", "f1")])
    w(tabel(["Agen / baseline", "Benar", "Akurasi", "Macro-F1", "P BUY", "R BUY", "F1 BUY", "P HOLD", "R HOLD", "F1 HOLD",
             "P SELL", "R SELL", "F1 SELL"], baris, kanan=tuple(range(2, 13))))
    w("\nP = precision, R = recall. Precision kelas yang tidak pernah ditebak ditulis 0.\n")
    w(f"#### Perbandingan berpasangan di T+{h}\n")
    w(pasangan_md(["H1", "H2", "H3", "RQ3"], h))
    w("")
    w(f"#### Confusion matrix di T+{h}\n")
    baris = []
    for p in PELAKU:
        m = MH[h][p]["matriks"]
        for k in KELAS:
            baris.append([NAMA.get(p, p), f"{k} ({lab[k]})"] + [m[k].get(d, 0) for d in (*KELAS, TV)])
    w(tabel(["Agen / baseline", "Label", "Diputuskan BUY", "Diputuskan HOLD", "Diputuskan SELL", "Tidak valid"], baris,
            kanan=(2, 3, 4, 5)))
    w("")


for i, h in enumerate((5, 1, 2, 3, 4), 6):
    rinci_horizon(h, i)
w("### 9.11 Catatan hasil per horizon\n")
for p in ("Claude A", "DeepSeek A"):
    tinggi = max(HZ, key=lambda h: MH[h][p]["macro_f1"])
    rendah = min(HZ, key=lambda h: MH[h][p]["macro_f1"])
    w(f"- Macro-F1 {p} paling tinggi di T+{tinggi} ({koma(MH[tinggi][p]['macro_f1'])}) dan paling rendah di T+{rendah} "
      f"({koma(MH[rendah][p]['macro_f1'])}).")
w("- Selisih Macro-F1 Claude A dan DeepSeek A: " + ", ".join(f"T+{h} {selisih(sel_h1[h])}" for h in HZ) + ". Selisih "
  f"di T+5 paling kecil; yang paling besar ada di T+{h_maks}.")
w(f"- Posisi terhadap baseline ikut berubah: di T+1 kedua agen {kalimat_posisi('macro_f1', 1)}, sedangkan di T+5 kedua agen "
  f"{kalimat_posisi('macro_f1', 5)}.")
w("- Karena semua hasil ini eksploratif, perbedaan antarhorizon tidak dipakai untuk mengganti horizon utama dan tidak diuji "
  "secara statistik.\n")

# ================= 10. pendukung =================
w("## 10. Analisis pendukung lintas RQ\n")
w("### 10.1 Uji kepekaan ambang (mendukung RQ1 dan RQ2)\n")
kol_a = ["Claude A", "DeepSeek A", "Claude B", "DeepSeek B", "Claude C", "DeepSeek C", "RSI", "Selalu BUY", "Selalu HOLD"]
w(tabel(["Ambang", "Label BUY / HOLD / SELL"] + kol_a,
        [[f"±{koma(float(r['ambang_persen']), 1)}%", f"{r['label_buy']} / {r['label_hold']} / {r['label_sell']}"]
         + [koma(float(r[k])) for k in kol_a] for r in ambang], kanan=tuple(range(2, 2 + len(kol_a)))))
w(f"\nAngka di tabel adalah Macro-F1 pada horizon T+5. Selisih Claude A dan DeepSeek A paling besar {koma(sel_amb)} di semua "
  "ambang. Momentum tidak ikut karena aturan ambangnya pada uji kepekaan belum ditetapkan.\n")
w("### 10.2 Konsistensi u1 vs u2 (validitas semua RQ)\n")
hari_u2 = sorted({r["tanggal"] for r in u12})
assert hari_u2 == sorted(u2_sudah)
w(f"Hari u2 yang sudah berjalan: {gabung(tgl(t) for t in hari_u2)}"
  + (f" (hari u2 {gabung(tgl(t) for t in u2_belum)} belum berjalan)" if u2_belum else "")
  + f". Setiap baris berisi {len(hari_u2) * 4} pasangan.\n")
baris = []
for (m, kd), lab in KODE.items():
    r = ring_u12[(m, kd)]
    assert int(r["pasangan"]) == len(hari_u2) * 4
    ubah = Counter(f"{x['u1']} → {x['u2']}" for x in u12 if x["model"] == m and x["kondisi"] == kd and x["sama"] == "False")
    baris.append([NAMA[lab], f"{r['sama']} dari {r['pasangan']}", persen(float(r["proporsi_sama"]) * 100, 0),
                  r["memuat_tidak_valid"], "; ".join(f"{k} ({n})" for k, n in ubah.most_common()) or "–"])
w(tabel(["Kombinasi", "Keputusan sama", "Proporsi", "Pasangan memuat tidak valid", "Perubahan keputusan"], baris, kanan=(1, 2, 3)))
w("\nTemperature diminta 0 untuk kedua model, tetapi di setiap kondisi keputusan DeepSeek lebih sering berubah saat dijalankan "
  "ulang dibanding Claude.\n")
w("### 10.3 Kualitas data (validitas semua RQ)\n")
ulang = Counter(KODE[(r["model"], r["kondisi"])] for r in token_run if int(r["jumlah_percobaan"]) > 1)
batas = Counter(KODE[(r["model"], r["kondisi"])] for r in token_run if r["pernah_batas_langkah"] == "True")
w(tabel(["Kombinasi", "Run (s.d. 27 Nov)", "Jawaban tidak valid", "Run yang diulang", "Pernah mencapai batas langkah"],
        [[NAMA[k], len(kasus_semua), inv96[k], ulang.get(k, 0), batas.get(k, 0)] for k in KOMBO], kanan=(1, 2, 3, 4)))
w("\n- Hari yang tidak terekam: 6 November 2026. Sesuai aturan K4, hari itu tidak diganti, jadi data resmi paling banyak "
  "29 hari bursa (116 kasus per model per kondisi).")
w("- Semua run dijawab oleh model yang diminta.")
w("- Penandaan ex-dividen dan pemecahan saham (Amandemen 1, A1.4): tidak tercatat dividen atau pemecahan saham di data harga "
  "19 Okt – 27 Nov. Pencocokan dengan keterbukaan informasi BEI belum dilakukan. Ada berita tanggal 20 Nov tentang dividen "
  "interim BBCA; bila tanggal ex-dividennya jatuh sebelum 11 Des, kasus BBCA yang jendela T+5-nya memuat tanggal itu harus "
  "ditandai.")
w("- Audit penyedia OpenRouter: belum dilakukan, karena perlu API key OpenRouter.\n")
w("### 10.4 Jumlah token per kasus (tambahan, tidak dipraregistrasi)\n")
baris = []
for (m, kd), lab in KODE.items():
    r = token[(m, kd)]
    baris.append([NAMA[lab], ribuan(int(r["masukan_rata2"])), ribuan(int(r["keluaran_rata2"])),
                  ribuan(int(r["penalaran_rata2"])), ribuan(int(r["total_rata2"])), r["pernah_batas_langkah"]])
w(tabel(["Kombinasi", "Token input rata-rata", "Token output rata-rata", "Token reasoning rata-rata", "Total rata-rata",
         "Pernah mencapai batas langkah"], baris, kanan=(1, 2, 3, 4, 5)))
w(f"\nToken reasoning sudah termasuk dalam token output. DeepSeek A memakai {koma(tk['DeepSeek A'] / tk['Claude A'], 2)} kali "
  f"token Claude A. Dibanding alur tetap, kondisi A memakai {koma(tk['Claude A'] / tk['Claude C'], 2)} kali token untuk Claude "
  f"dan {koma(tk['DeepSeek A'] / tk['DeepSeek C'], 2)} kali untuk DeepSeek. Run yang pernah mencapai batas langkah kehilangan "
  "catatan token panggilan terakhirnya. Konversi ke rupiah belum dilakukan.\n")

# ================= 11. paper trading =================
w("## 11. Di luar RQ: simulasi paper trading Rp1 juta per strategi per bank\n")
w("> Simulasi ini **tidak menjawab RQ mana pun** dan berada **di luar rancangan penelitian**, karena penelitian tidak mengukur "
  "kinerja portofolio. Hasilnya hanya informasi tambahan dan **bukan saran investasi**.\n")
w("### 11.1 Aturan umum\n")
w("- Modal **Rp1.000.000 untuk setiap strategi di setiap bank**. Setiap bank dihitung terpisah. Gabungan empat bank berarti "
  "modal Rp4.000.000 per strategi.")
w("- Ada 10 strategi, sama dengan yang dievaluasi: enam kombinasi model × kondisi dan empat baseline.")
w("- Saham dianggap bisa dibeli pecahan (tanpa batasan lot).")
w("- Sinyal hari T dibuat setelah pasar tutup, jadi pembelian paling cepat di harga buka hari bursa berikutnya.")
w("- Tanpa *short selling* (jual dulu, beli belakangan): sinyal SELL tidak pernah membuka posisi jual.")
w("- Biaya beli 0,15% dan biaya jual 0,25% (biaya jual sudah termasuk pajak 0,1%).")
w("- Sinyal dipakai dari 26 Okt s.d. 26 Nov 2026; transaksi berjalan 27 Okt s.d. 27 Nov 2026 (24 hari bursa). Hari tanpa "
  "sinyal (6 Nov) berarti tidak ada tindakan.")
w("- Ada dua aturan simulasi: **simulasi 1 per horizon** (bagian 11.2) dan **simulasi 2 ikut sinyal** (bagian 11.3).\n")

# ---- 11.2 simulasi 1
w("### 11.2 Simulasi 1: per horizon T+1 s.d. T+5 (T+5 utama)\n")
w("#### Aturan simulasi 1\n")
w("- Sinyal BUY di hari T, saat tidak sedang memegang saham bank itu: **beli di harga buka T+1, jual di harga tutup T+h**. "
  "Saham dipegang selama h hari bursa, sama dengan jendela label T+h, kecuali jeda semalam dari harga tutup T ke harga buka T+1.")
w("- Sinyal yang muncul saat masih memegang saham tidak dipakai. Sinyal di hari jual boleh dipakai lagi, karena sudah setelah "
  "pasar tutup.")
w("- SELL, HOLD, dan jawaban tidak valid berarti tidak membeli.")
w("- Sinyal BUY yang hari jualnya (T+h) jatuh setelah 27 Nov tidak dipakai, jadi semua transaksi selesai paling lambat 27 Nov.")
w("- **Selalu BUY di simulasi ini tidak sama dengan buy & hold**: saham dijual setiap h hari lalu dibeli lagi besok paginya, "
  "ada biaya di setiap transaksi, dan beberapa hari terakhir tidak dipakai karena hari jualnya lewat 27 Nov. Buy & hold yang "
  "sebenarnya ada di simulasi 2.")
w("- Selalu HOLD tidak pernah membeli, jadi nilainya tetap Rp1.000.000 di setiap bank.\n")
w("#### Ringkasan semua horizon\n")
w(gambar("paper_trading_horizon", "Grafik garis return gabungan empat bank dari T+1 sampai T+5 untuk lima strategi, dengan "
         "garis putus-putus buy and hold") + "\n")
w("**Nilai akhir gabungan empat bank (modal Rp4.000.000 per strategi)**. Nilai tertinggi di setiap horizon ditebalkan.\n")
terbaik = {h: max(STRAT, key=lambda s: int(pt1[("T+" + str(h), s)]["nilai_akhir_gabungan"])) for h in HZ}
baris = []
for s in STRAT:
    sel = []
    for h in HZ:
        teks = nilai_ret(int(pt1[("T+" + str(h), s)]["nilai_akhir_gabungan"]), 4 * MODAL)
        sel.append(f"**{teks}**" if terbaik[h] == s else teks)
    baris.append([s] + sel)
w(tabel(["Strategi", "T+1", "T+2", "T+3", "T+4", "T+5 (utama)"], baris, kanan=(1, 2, 3, 4, 5)))
w("\n**Jumlah transaksi (yang rugi dalam kurung)**:\n")
w(tabel(["Strategi", "T+1", "T+2", "T+3", "T+4", "T+5 (utama)"],
        [[s] + [pt1[("T+" + str(h), s)]["jumlah_transaksi"] + " (" + pt1[("T+" + str(h), s)]["transaksi_rugi"] + ")"
                for h in HZ] for s in STRAT], kanan=(1, 2, 3, 4, 5)))
urut5 = sorted(STRAT, key=lambda s: -r5[s])
kal = "Di T+5, urutan return gabungan: " + "; ".join(f"{s} {persen(r5[s], 2, True)}" for s in urut5) + "."
maks_sim1 = max(float(pt1[("T+" + str(h), s)]["return_gabungan_persen"]) for h in HZ for s in STRAT)
if maks_sim1 < bh_ikut:
    kal += (f" Tidak ada strategi di simulasi 1, di horizon mana pun, yang melampaui buy & hold pada simulasi 2 "
            f"({persen(bh_ikut, 2, True)}).")
w("\n" + kal + "\n")


def rinci_pt1(h):
    w(f"#### Simulasi 1, horizon T+{h} ({'utama' if h == 5 else 'eksploratif'})\n")
    w(f"**Nilai akhir Rp1.000.000 per strategi per bank, horizon T+{h}**\n")
    baris = []
    for s in STRAT:
        r = pt1[(f"T+{h}", s)]
        sel = []
        for b in BANK:
            if int(r[f"transaksi_{b}"]) == 0:
                sel.append(f"{rp(int(r[f'nilai_akhir_{b}']))} (tidak pernah beli)")
            else:
                sel.append(nilai_ret(int(r[f"nilai_akhir_{b}"])))
        baris.append([s] + sel + [nilai_ret(int(r["nilai_akhir_gabungan"]), 4 * MODAL)])
    w(tabel(["Strategi", "BBCA", "BBRI", "BMRI", "BBNI", "Gabungan 4 bank (modal Rp4 juta)"], baris, kanan=(1, 2, 3, 4, 5)))
    w(f"\n**Statistik transaksi, horizon T+{h}**\n")
    baris = []
    for s in STRAT:
        r = pt1[(f"T+{h}", s)]
        baris.append([s, r["jumlah_transaksi"], r["transaksi_untung"], r["transaksi_rugi"], f"{r['buy_dipakai']} dari {r['sinyal_buy']}",
                      r["buy_tidak_dipakai_masih_pegang"], r["buy_tidak_dipakai_lewat_27_nov"],
                      f"{r['hari_pegang']} ({persen(float(r['hari_pegang_persen']), 1)})", rp(int(r["biaya_gabungan"])),
                      f"{rp(int(r['nilai_terendah_gabungan']))} ({tgl(r['tanggal_terendah'])})"])
    w(tabel(["Strategi", "Transaksi", "Untung", "Rugi", "BUY dipakai", "BUY tidak dipakai: masih memegang",
             "BUY tidak dipakai: lewat 27 Nov", "Hari pegang (dari 96)", "Total biaya", "Nilai gabungan terendah"], baris,
            kanan=(1, 2, 3, 5, 6, 7, 8)))
    w("\nHari pegang = jumlah hari bursa saat saham dipegang, dijumlah untuk empat bank (paling banyak 24 × 4 = 96).\n")
    if h == 5:
        w("**Daftar semua transaksi, horizon T+5**\n")
        daftar = [x for x in trx1 if x["horizon"] == "T+5"]
        w(tabel(["No", "Strategi", "Bank", "Sinyal", "Label T+5 (return T ke T+5)", "Beli (harga buka)", "Jual (harga tutup)", "Return"],
                [[i, x["strategi"], x["bank"], tgl(x["tanggal_sinyal"]),
                  f"{x['label']} ({persen(float(x['return_label_persen']), 2, True)})",
                  f"{tgl(x['tanggal_beli'])} @ {ribuan(float(x['harga_beli']))}", f"{tgl(x['tanggal_jual'])} @ {ribuan(float(x['harga_jual']))}",
                  persen(float(x["return_persen"]), 2, True)] for i, x in enumerate(daftar, 1)], kanan=(0, 7)))
        benar_buy = sum(1 for x in daftar if x["label"] == "BUY")
        w(f"\nDari {len(daftar)} transaksi T+5, {benar_buy} berasal dari sinyal yang labelnya memang BUY. Return transaksi bisa "
          "berbeda dari return label karena beli di harga buka T+1 (bukan harga tutup T) dan sudah dipotong biaya.\n")
    else:
        w(f"Daftar semua transaksi horizon T+{h} ada di [daftar transaksi paper trading]({TRX_MD}).\n")


for h in (5, 1, 2, 3, 4):
    rinci_pt1(h)
w("#### Contoh hitungan satu transaksi simulasi 1\n")
cth = next(x for x in trx1 if x["horizon"] == "T+5" and x["strategi"] == "DeepSeek A (agen + berita)" and x["bank"] == "BBCA")
f_cth = float(cth["harga_jual"]) * 0.9975 / (float(cth["harga_beli"]) * 1.0015)
assert abs(f_cth - float(cth["faktor"])) < 1e-6
w(f"DeepSeek A (agen + berita), BBCA, horizon T+5, transaksi pertama: sinyal BUY tanggal {tgl(cth['tanggal_sinyal'])}, beli "
  f"{tgl(cth['tanggal_beli'])} di harga buka {ribuan(float(cth['harga_beli']))}, jual {tgl(cth['tanggal_jual'])} (T+5) di harga "
  f"tutup {ribuan(float(cth['harga_jual']))}.\n")
w(tabel(["Langkah", "Hitungan", "Hasil"], [
    ["Faktor transaksi", f"({ribuan(float(cth['harga_jual']))} × 0,9975) / ({ribuan(float(cth['harga_beli']))} × 1,0015)", koma(f_cth, 6)],
    ["Nilai setelah transaksi", f"Rp1.000.000 × {koma(f_cth, 6)}", f"{rp(MODAL * f_cth)} ({persen((f_cth - 1) * 100, 2, True)})"],
], kanan=(2,)))
w("\nNilai akhir per bank = Rp1.000.000 × hasil kali faktor semua transaksi di bank itu. Setiap nilai akhir sudah dihitung "
  "tiga cara (simulasi harian dan daftar transaksi di skrip 07, lalu hitung ulang di skrip 10) dan hasilnya sama.\n")

# ---- 11.3 simulasi 2
w("### 11.3 Simulasi 2: ikut sinyal (beli saat BUY, jual saat SELL)\n")
w("#### Aturan simulasi 2\n")
w("- BUY = beli kalau belum memegang saham. SELL = jual kalau sedang memegang. HOLD, jawaban tidak valid, dan hari tanpa "
  "sinyal = tidak ada tindakan, jadi saham terus dipegang sampai ada SELL.")
w("- Beli dan jual dieksekusi di harga buka hari bursa berikutnya. Posisi yang masih ada dijual di harga tutup 27 November 2026.")
w("- **Selalu BUY di simulasi ini sama dengan buy & hold**: satu kali beli pada 27 Okt, dijual 27 Nov.")
w("- Nilai harian dihitung seolah semua saham dijual di harga tutup hari itu (sudah dipotong biaya jual).\n")
w("#### Hasil Rp1 juta per strategi per bank (simulasi 2)\n")
baris = []
for s in STRAT:
    r = pt2[s]
    sel = []
    for b in BANK:
        if int(r[f"transaksi_{b}"]) == 0:
            sel.append(f"{rp(int(r[f'nilai_akhir_{b}']))} (tidak pernah beli)")
        else:
            sel.append(nilai_ret(int(r[f"nilai_akhir_{b}"])))
    baris.append([s] + sel + [nilai_ret(int(r["nilai_akhir_gabungan"]), 4 * MODAL)])
w(tabel(["Strategi", "BBCA", "BBRI", "BMRI", "BBNI", "Gabungan 4 bank (modal Rp4 juta)"], baris, kanan=(1, 2, 3, 4, 5)))
w("\n" + gambar("paper_trading_per_bank", "Empat panel grafik garis nilai harian Rp1 juta per strategi di BBCA, BBRI, BMRI, dan BBNI") + "\n")
w("**Dibandingkan selalu BUY (buy & hold) di bank yang sama**\n")
bh = pt2["Selalu BUY"]


def banding(d):
    return "sama" if abs(d) < 0.005 else (f"unggul {persen(d, 2, True)}" if d > 0 else f"kalah {persen(d, 2, True)}")


baris = []
for s in STRAT:
    if s == "Selalu BUY":
        continue
    sel = [banding(float(pt2[s][f"return_{b}_persen"]) - float(bh[f"return_{b}_persen"])) for b in BANK]
    sel.append(banding(float(pt2[s]["return_gabungan_persen"]) - float(bh["return_gabungan_persen"])))
    baris.append([s] + sel)
w(tabel(["Strategi", "BBCA", "BBRI", "BMRI", "BBNI", "Gabungan"], baris))
unggul = [s for s in STRAT if s not in ("Selalu BUY", "Selalu HOLD") and r_ikut[s] > bh_ikut]
w("\nSelisih dalam poin persen return terhadap buy & hold di bank yang sama. Pada gabungan empat bank, "
  + (f"hanya {len(unggul)} dari 8 strategi aktif yang melampaui buy & hold: {gabung(unggul)}." if unggul
     else "tidak ada strategi aktif yang melampaui buy & hold.") + "\n")
w("#### Gabungan empat bank (simulasi 2)\n")
w(gambar("paper_trading_gabungan", "Grafik garis nilai harian gabungan empat bank, modal Rp4 juta, untuk lima strategi") + "\n")
w(tabel(["Strategi", "Nilai akhir", "Return", "Transaksi", "Untung", "Rugi", "Waktu memegang saham", "Total biaya"],
        [[s, rp(int(pt2[s]["nilai_akhir_gabungan"])), persen(float(pt2[s]["return_gabungan_persen"]), 2, True),
          pt2[s]["jumlah_transaksi"], pt2[s]["transaksi_untung"], pt2[s]["transaksi_rugi"],
          persen(float(pt2[s]["waktu_pegang_persen"]), 1), rp(int(pt2[s]["biaya_gabungan"]))]
         for s in sorted(STRAT, key=lambda x: -float(pt2[x]["return_gabungan_persen"]))], kanan=(1, 2, 3, 4, 5, 6, 7)))
w("\nSatu transaksi = satu kali beli lalu jual. Waktu memegang saham = persentase hari bursa yang ditutup dengan memegang "
  "saham, dirata-rata untuk empat bank. Persentase return gabungan sama dengan rata-rata return keempat bank, karena modal "
  "setiap bank sama.\n")
w("#### Fase rugi selama periode (simulasi 2)\n")
w(tabel(["Strategi", "Nilai gabungan terendah", "Tanggal", "Hari di bawah modal", "Transaksi rugi"],
        [[s, f"{rp(int(min2[s]['nilai_terendah_gabungan']))} ({persen((int(min2[s]['nilai_terendah_gabungan']) / 4e6 - 1) * 100, 2, True)})",
          tgl(min2[s]["tanggal_terendah"]), min2[s]["hari_di_bawah_modal"], f"{min2[s]['transaksi_rugi']} dari {min2[s]['transaksi_selesai']}"]
         for s in STRAT], kanan=(1, 3)))
rugi2 = [x for x in trx2 if float(x["return_persen"]) < 0]
w("\nTransaksi yang rugi:\n")
w(tabel(["Strategi", "Bank", "Beli (harga buka)", "Jual", "Return", "Nilai akhir dari Rp1 juta"],
        [[x["strategi"], x["bank"], f"{tgl(x['tanggal_beli'])} @ {ribuan(float(x['harga_beli']))}",
          f"{tgl(x['tanggal_jual'])} @ {ribuan(float(x['harga_jual']))}", persen(float(x["return_persen"]), 2, True),
          rp(int(x["nilai_akhir_dari_1_juta"]))] for x in rugi2], kanan=(4, 5)))
t3 = next(r for r in kurva2 if r["tanggal"] == "2026-11-03")
pernah_beli = [s for s in STRAT if int(pt2[s]["jumlah_transaksi"]) > 0]
rugi_3nov = [s for s in pernah_beli if int(t3[s]) < 4 * MODAL]
w(f"\nPada 3 November, saat harga keempat bank berada di sekitar titik terendahnya, nilai gabungan {len(rugi_3nov)} dari "
  f"{len(pernah_beli)} strategi yang pernah membeli saham berada di bawah modal Rp4.000.000"
  + (f": {gabung(rugi_3nov)}." if rugi_3nov else ".") + "\n")
w("#### Varian aturan: HOLD diartikan jual dan keluar (simulasi 2)\n")
w(tabel(["Strategi", "Nilai akhir gabungan", "Return", "Return aturan utama"],
        [[s, rp(int(var2[s]["nilai_akhir_gabungan"])), persen(float(var2[s]["return_persen"]), 2, True),
          persen(r_ikut[s], 2, True)] for s in STRAT], kanan=(1, 2, 3)))
lain = [s for s in STRAT if s not in ("Selalu BUY", "Selalu HOLD")]
assert all(float(var2[s]["return_persen"]) < float(var2["Selalu BUY"]["return_persen"]) for s in lain)
w("\nDengan aturan ini, semua strategi lain berada di bawah selalu BUY (buy & hold). Hasil simulasi sangat bergantung pada arti "
  "satu label.\n")
w("#### Daftar semua transaksi (simulasi 2)\n")
w(tabel(["No", "Strategi", "Bank", "Beli (tanggal @ harga buka)", "Jual (tanggal @ harga)", "Faktor", "Return", "Nilai akhir dari Rp1 juta"],
        [[i, x["strategi"], x["bank"], f"{tgl(x['tanggal_beli'])} @ {ribuan(float(x['harga_beli']))}",
          f"{tgl(x['tanggal_jual'])} @ {ribuan(float(x['harga_jual']))}", koma(float(x["faktor"]), 4),
          persen(float(x["return_persen"]), 2, True), rp(int(x["nilai_akhir_dari_1_juta"]))]
         for i, x in enumerate(trx2, 1)], kanan=(0, 5, 6, 7)))
w("\nJual dengan tanda (tutup) memakai harga tutup 27 Nov; jual lainnya memakai harga buka. Nilai akhir per bank adalah hasil "
  "kali faktor semua transaksi di bank itu dikali Rp1.000.000.\n")
w("#### Contoh hitungan manual: DeepSeek A (agen + berita), BBCA, modal Rp1.000.000 (simulasi 2)\n")
dsb = [x for x in trx2 if x["strategi"] == "DeepSeek A (agen + berita)" and x["bank"] == "BBCA"]
baris, f_total, faktor = [], 1.0, []
for x in dsb:
    f = float(x["harga_jual"]) * 0.9975 / (float(x["harga_beli"]) * 1.0015)
    f_total *= f
    faktor.append(koma(f, 6))
    baris.append([f"Beli {tgl(x['tanggal_beli'])} @ {ribuan(float(x['harga_beli']))}, jual {tgl(x['tanggal_jual'])} @ {ribuan(float(x['harga_jual']))}",
                  f"({ribuan(float(x['harga_jual']))} × 0,9975) / ({ribuan(float(x['harga_beli']))} × 1,0015)", koma(f, 6)])
baris.append(["Nilai akhir", "Rp1.000.000 × " + " × ".join(faktor) + f" = Rp1.000.000 × {koma(f_total, 6)}",
              f"{rp(MODAL * f_total)} ({persen((f_total - 1) * 100, 2, True)})"])
assert abs(MODAL * f_total - int(pt2["DeepSeek A (agen + berita)"]["nilai_akhir_BBCA"])) <= 1
w(tabel(["Langkah", "Hitungan", "Hasil"], baris, kanan=(2,)))
w("")

# ---- 11.4 harga
w("### 11.4 Pergerakan harga empat bank\n")
w(gambar("pergerakan_harga", "Grafik garis perubahan harga tutup BBCA, BBRI, BMRI, dan BBNI dari 26 Oktober sampai 27 November 2026") + "\n")
w(tabel(["Tanggal"] + list(BANK), [[tgl(r["tanggal"])] + [persen(float(r[b]), 2, True) for b in BANK] for r in harga],
        kanan=(1, 2, 3, 4)))
terendah = {b: min(harga[1:], key=lambda r: float(r[b])) for b in BANK}
w("\nPerubahan harga tutup dihitung dari harga tutup 26 Oktober 2026. Titik terendah: "
  + "; ".join(f"{b} {tgl(terendah[b]['tanggal'])} ({persen(float(terendah[b][b]), 2, True)})" for b in BANK)
  + ". Sesudah itu keempatnya naik sampai 27 November: "
  + "; ".join(f"{b} {persen(float(harga[-1][b]), 2, True)}" for b in BANK) + ".\n")

# ---- 11.5 catatan
w("### 11.5 Catatan simulasi\n")
w("- Dengan Rp1 juta per bank, pembelian per lot (100 lembar) sebenarnya mungkin: harga satu lot paling mahal selama periode "
  "ini " + "; ".join(f"{b} {rp(lot[b])}" for b in BANK) + ". Tetapi akan ada sisa uang yang tidak terbelikan, jadi hasil nyata "
  "bisa sedikit berbeda dari simulasi saham pecahan.")
w("- Periodenya hanya sekitar satu bulan dan pasar sedang naik kuat setelah awal November, jadi buy & hold sulit dikalahkan.")
w(f"- Hasil dua simulasi bisa berbeda jauh untuk strategi yang sama. Contohnya DeepSeek A: "
  f"{persen(r5['DeepSeek A (agen + berita)'], 2, True)} di simulasi 1 (T+5) dan {persen(r_ikut['DeepSeek A (agen + berita)'], 2, True)} "
  "di simulasi 2. Jadi hasil paper trading sangat bergantung pada aturan yang dipilih.")
w("- Hasil akhir juga bergantung pada tanggal simulasi dihentikan (lihat fase rugi di bagian 11.3).\n")

# ================= 12. keterbatasan =================
w("## 12. Keterbatasan hasil sementara\n")
naik_min = min(float(harga[-1][b]) for b in BANK)
naik_maks = max(float(harga[-1][b]) for b in BANK)
assert naik_min > 0
for s in [
    f"Data baru {len(kasus)} dari paling banyak 116 kasus berlabel per model per kondisi, dan semuanya berasal dari satu "
    f"periode pasar yang secara keseluruhan naik (keempat bank naik {persen(naik_min, 1)} sampai {persen(naik_maks, 1)} "
    "selama 26 Okt – 27 Nov).",
    "Kasus pada hari berdekatan saling terkait karena jendela T+5-nya tumpang tindih; 19 hari bursa hanya setara sekitar empat "
    "jendela lima hari yang tidak tumpang tindih.",
    "Belum ada uji statistik dan interval kepercayaan, jadi selisih di halaman ini tidak boleh dibaca sebagai bermakna atau tidak "
    "bermakna.",
    "Data harga yang dipakai belum final; label resmi dihitung dari data harga final yang diambil setelah 11 Desember 2026.",
    "Hasil T+1 sampai T+4 eksploratif dan tidak dipakai untuk mengganti horizon utama.",
    "Penilaian juri LLM, validasi kappa, dan audit penyedia belum dilakukan.",
    "Hasil berlaku untuk prompt `live-prompt-v2`, satu versi tiap model, empat bank, dan satu periode pasar.",
    "Simulasi paper trading memakai aturan buatan dan saham pecahan; hasilnya tidak mewakili kinerja investasi nyata.",
]:
    w(f"- {s}")
w("")

# ================= 13. bukti =================
w("## 13. Bukti perhitungan\n")
w("Semua angka di halaman ini berasal dari skrip di [`v1-sementara/skrip`](v1-sementara/skrip). Output setiap skrip disimpan "
  "apa adanya di [`v1-sementara/hasil/log`](v1-sementara/hasil/log). Log skrip 01 sampai 08 mencatat waktu jalan, commit "
  "repo utama, hash SHA-256 data input, dan hash SHA-256 file rumus. Skrip 09 dan 10 hanya membaca file CSV.\n")
isi_skrip = {"01_kinerja": "Kinerja T+5 untuk RQ1, RQ2, dan bagian kinerja RQ3",
             "02_perilaku_tools": "Perilaku tools dan kesamaan A vs C (RQ3)",
             "03_konsistensi": "Konsistensi u1 vs u2",
             "04_ketahanan": "Kinerja lengkap per horizon T+1 s.d. T+5 dan uji kepekaan ambang",
             "05_klaim_numerik": "Klaim numerik (RQ4)", "06_token": "Jumlah token",
             "07_paper_trading": "Paper trading: simulasi 1 per horizon dan simulasi 2 ikut sinyal",
             "08_tabel_kasus": "Tabel per kasus", "09_grafik": "Grafik SVG dari file CSV"}
baris = []
for nama, isi in isi_skrip.items():
    p = LOG / f"{nama}.txt"
    nilai_hash = hashlib.sha256(p.read_bytes()).hexdigest()
    baris.append([f"`{nama}.py`", isi, f"[{nama}.txt](v1-sementara/hasil/log/{nama}.txt)", f"`{nilai_hash[:16]}…`"])
baris.append(["`10_readme.py`", "Membuat halaman ini dan daftar transaksi dari file CSV",
              "[10_readme.txt](v1-sementara/hasil/log/10_readme.txt)", "–"])
w(tabel(["Skrip", "Isi", "Log", "SHA-256 log (16 karakter awal)"], baris))
w("\nRingkasan seluruh jalan beserta SHA-256 lengkap setiap log ada di "
  "[`00_ringkasan_jalan.txt`](v1-sementara/hasil/log/00_ringkasan_jalan.txt).\n")
w("**Pengecekan otomatis yang harus lolos sebelum halaman ini dibuat**\n")
w("- Metrik T+5 dari skrip 01 sama dengan metrik T+5 dari skrip 04 (dihitung terpisah).")
w("- Semua metrik di halaman ini dihitung ulang dari `tabel_kasus.csv` dan sama dengan hasil skrip 01 dan 04.")
w("- Nilai akhir paper trading sama bila dihitung dari simulasi harian, dari daftar transaksi, dan dihitung ulang di skrip 10.")
w("- Kalimat kesimpulan di halaman ini disusun dari data atau dicek dengan assert.\n")
w("**Hash yang bisa dicocokkan**\n")
w(f"- Commit repo utama: `{commit}`.")
w(f"- Hash SHA-256 gabungan data input ({hash_data.group(2)} file, hanya dibaca): `{hash_data.group(1)}`.")
w("- File rumus di [`v1-sementara/rumus/evaluasi`](v1-sementara/rumus/evaluasi) adalah salinan persis dari repo utama. Hash "
  "SHA-256 ketiganya sama dengan hash yang tercatat di praregistrasi 26 Oktober 2026:\n")
w(tabel(["File", "Isi", "SHA-256"], [
    ["`inti.py`", "Label dan skor", f"`{hash_rumus['inti.py']}`"],
    ["`pembanding.py`", "Empat baseline", f"`{hash_rumus['pembanding.py']}`"],
    ["`klaim_numerik.py`", "Klaim numerik RQ4", f"`{hash_rumus['klaim_numerik.py']}`"],
]))
w("\n**Menjalankan ulang** butuh akses ke repo utama yang privat:\n")
w("```bash\ncd v1-sementara/skrip\nREPO_UTAMA=/jalur/ke/idx-stock-ai-agent-research python -B jalankan_semua.py\n```\n")
w("Grafik dan halaman ini bisa dibuat ulang tanpa repo utama, karena hanya membaca file CSV: `python -B 09_grafik.py` lalu "
  "`python -B 10_readme.py`.\n")

# ================= 14. file =================
w("## 14. Daftar file data\n")
deskripsi = {
    "tabel_kasus.csv": "Satu baris per kasus: return dan label T+1 s.d. T+5, RSI-14 dan sinyal RSI, momentum dan sinyalnya, keputusan keenam kombinasi",
    "ringkasan_kinerja.csv": "Metrik kinerja T+5 semua agen dan baseline (RQ1, RQ2, RQ3)",
    "perbandingan_berpasangan.csv": "Selisih dan kasus berbeda untuk H1, H2, H3, dan A vs C di T+5",
    "kinerja_per_horizon.csv": "Metrik lengkap (akurasi, Macro-F1, precision, recall, F1) per horizon untuk semua agen dan baseline",
    "perbandingan_per_horizon.csv": "Perbandingan berpasangan H1, H2, H3, dan A vs C per horizon",
    "confusion_matrix_per_horizon.csv": "Confusion matrix per horizon untuk semua agen dan baseline",
    "ketahanan_horizon.csv": "Macro-F1 per horizon dan distribusi label",
    "ketahanan_ambang.csv": "Macro-F1 per ambang",
    "perilaku_tools_per_run.csv": "Perilaku tools setiap run kondisi A dan B: jumlah panggilan, putaran, pola, query",
    "ringkasan_perilaku_tools.csv": "Ringkasan perilaku tools per model dan kondisi",
    "kesamaan_agen_vs_alur_tetap.csv": "Kesamaan keputusan kondisi A dan C",
    "konsistensi_u1_u2.csv": "Keputusan u1 dan u2 per pasangan",
    "ringkasan_konsistensi.csv": "Ringkasan konsistensi per model dan kondisi",
    "klaim_numerik_per_narasi.csv": "Jumlah klaim per narasi dan angka yang tidak ditemukan (tanpa teks narasi)",
    "ringkasan_klaim_numerik.csv": "Ringkasan klaim numerik per model",
    "token_per_run.csv": "Token per run dan jumlah percobaan",
    "ringkasan_token.csv": "Rata-rata token per model dan kondisi",
    "paper_trading_horizon_ringkasan.csv": "Simulasi 1: nilai akhir Rp1 juta per strategi per bank per horizon, beserta statistik transaksi",
    "paper_trading_horizon_transaksi.csv": "Simulasi 1: semua transaksi per horizon, termasuk label dan return label sinyalnya",
    "paper_trading_horizon_kurva_harian.csv": "Simulasi 1: nilai harian gabungan empat bank per horizon",
    "paper_trading_ringkasan.csv": "Simulasi 2: nilai akhir Rp1 juta per strategi per bank dan gabungannya",
    "paper_trading_transaksi.csv": "Simulasi 2: semua transaksi",
    "paper_trading_kurva_per_bank.csv": "Simulasi 2: nilai harian per strategi per bank",
    "paper_trading_kurva_harian.csv": "Simulasi 2: nilai harian gabungan empat bank",
    "paper_trading_titik_terendah.csv": "Simulasi 2: titik terendah dan transaksi rugi",
    "paper_trading_varian_hold_keluar.csv": "Simulasi 2: hasil varian HOLD = keluar",
    "pergerakan_harga_bank.csv": "Perubahan harga tutup harian (%) dari 26 Oktober",
}
ada = {p.name for p in DATA.glob("*.csv")}
assert ada == set(deskripsi), ada ^ set(deskripsi)
w(tabel(["File", "Isi"], [[f"[`{n}`]({D}/{n})", d] for n, d in deskripsi.items()]))
w(f"\nSemua transaksi paper trading juga bisa dibaca sebagai tabel di [daftar transaksi paper trading]({TRX_MD}). Berita, "
  "harga mentah, dan narasi agen tidak dipublikasikan karena memuat konten pihak lain. Harga buka dan tutup hanya dicantumkan "
  "pada transaksi simulasi supaya hitungannya bisa dicek.\n")

# ================= 15. struktur =================
w("## 15. Struktur repo, versi, dan lisensi\n")
w("""```text
evaluasi-agen-react-bei/
├── README.md                    halaman ini (dibuat otomatis oleh 10_readme.py)
├── LICENSE                      lisensi MIT untuk kode
├── LICENSE-DATA                 lisensi CC BY 4.0 untuk data, grafik, dan dokumen
└── v1-sementara/
    ├── README.md                panduan isi folder
    ├── rumus/evaluasi/          salinan rumus dari repo utama (hash sama dengan praregistrasi)
    ├── skrip/                   skrip 01–10 dan jalankan_semua.py
    └── hasil/
        ├── daftar_transaksi_paper_trading.md   semua transaksi paper trading
        ├── log/                 output setiap skrip (bukti dijalankan)
        ├── data/                tabel CSV hasil perhitungan
        └── grafik/              grafik SVG versi terang dan gelap
```
""")
w(tabel(["Versi", "Tanggal", "Isi"], [
    ["v1 sementara", "30 November 2026", "Evaluasi deskriptif data 26 Okt – 27 Nov 2026 (berlabel s.d. 20 Nov)"],
    ["v2 final", "setelah 11 Desember 2026", "Hasil resmi dari repo utama: data lengkap, uji McNemar + Holm, IK 95%, juri LLM"],
]))
w("\nKode dirilis dengan lisensi [MIT](LICENSE). Data, grafik, dan dokumen dirilis dengan lisensi [CC BY 4.0](LICENSE-DATA).")


# ================= daftar isi =================
def jangkar_semua(baris_md):
    """Jangkar heading persis cara GitHub: huruf kecil, buang tanda baca, spasi jadi '-', duplikat diberi -1, -2."""
    pakai, hasil, dalam_kode = Counter(), [], False
    for b in baris_md:
        for x in b.split("\n"):
            if x.startswith("```"):
                dalam_kode = not dalam_kode
            m = re.match(r"^(#{1,6}) (.+)$", x)
            if m and not dalam_kode:
                dasar = re.sub(r"[^\w\- ]", "", m.group(2).strip().lower()).replace(" ", "-")
                j = dasar if pakai[dasar] == 0 else f"{dasar}-{pakai[dasar]}"
                pakai[dasar] += 1
                hasil.append((len(m.group(1)), m.group(2).strip(), j))
    return hasil


toc, bagian = [], ""
for level, judul, j in jangkar_semua(out):
    if level == 2:
        bagian = judul
        if judul not in ("Info evaluasi", "Daftar isi"):
            toc.append(f"- [{judul}](#{j})")
    elif level == 3:
        toc.append(f"  - [{judul}](#{j})")
    elif level == 4 and bagian.startswith("11."):      # paper trading: tiap horizon bisa langsung dibuka
        toc.append(f"    - [{judul}](#{j})")
out[out.index(TOC)] = "\n".join(toc)
teks = "\n".join(out) + "\n"
(AKAR / "README.md").write_text(teks, encoding="utf-8")

# ================= daftar transaksi =================
md = ["# Daftar transaksi paper trading (v1 sementara)\n",
      "Di luar rancangan penelitian dan bukan saran investasi. Aturan lengkap ada di "
      "[README bagian 11](../../README.md#11-di-luar-rq-simulasi-paper-trading-rp1-juta-per-strategi-per-bank). Modal "
      "Rp1.000.000 per strategi per bank; biaya beli 0,15% dan jual 0,25%. File ini dibuat otomatis oleh `10_readme.py` dari "
      "`paper_trading_horizon_transaksi.csv` dan `paper_trading_transaksi.csv`.\n",
      "## Daftar isi\n"]
for h in (5, 1, 2, 3, 4):
    n = sum(1 for x in trx1 if x["horizon"] == f"T+{h}")
    md.append(f"- [Simulasi 1, horizon T+{h}{' (utama)' if h == 5 else ''}: {n} transaksi]"
              f"(#simulasi-1-horizon-t{h}{'-utama' if h == 5 else ''})")
md.append(f"- [Simulasi 2, ikut sinyal: {len(trx2)} transaksi](#simulasi-2-ikut-sinyal)\n")
for h in (5, 1, 2, 3, 4):
    md.append(f"## Simulasi 1, horizon T+{h}{' (utama)' if h == 5 else ''}\n")
    md.append(f"Beli di harga buka T+1, jual di harga tutup T+{h}.\n")
    daftar = [x for x in trx1 if x["horizon"] == f"T+{h}"]
    md.append(tabel(["No", "Strategi", "Bank", "Sinyal", f"Label T+{h} (return T ke T+{h})", "Beli (harga buka)",
                     "Jual (harga tutup)", "Faktor", "Return"],
                    [[i, x["strategi"], x["bank"], tgl(x["tanggal_sinyal"]),
                      f"{x['label']} ({persen(float(x['return_label_persen']), 2, True)})",
                      f"{tgl(x['tanggal_beli'])} @ {ribuan(float(x['harga_beli']))}",
                      f"{tgl(x['tanggal_jual'])} @ {ribuan(float(x['harga_jual']))}", koma(float(x["faktor"]), 4),
                      persen(float(x["return_persen"]), 2, True)] for i, x in enumerate(daftar, 1)], kanan=(0, 7, 8)))
    md.append("")
md.append("## Simulasi 2, ikut sinyal\n")
md.append("Beli dan jual di harga buka hari bursa berikutnya; posisi yang tersisa dijual di harga tutup 27 Nov (tanda tutup).\n")
md.append(tabel(["No", "Strategi", "Bank", "Beli (tanggal @ harga buka)", "Jual (tanggal @ harga)", "Faktor", "Return",
                 "Nilai akhir dari Rp1 juta"],
                [[i, x["strategi"], x["bank"], f"{tgl(x['tanggal_beli'])} @ {ribuan(float(x['harga_beli']))}",
                  f"{tgl(x['tanggal_jual'])} @ {ribuan(float(x['harga_jual']))}", koma(float(x["faktor"]), 4),
                  persen(float(x["return_persen"]), 2, True), rp(int(x["nilai_akhir_dari_1_juta"]))]
                 for i, x in enumerate(trx2, 1)], kanan=(0, 5, 6, 7)))
md_teks = "\n".join(md) + "\n"
assert [j for _, _, j in jangkar_semua(md) if j.startswith("simulasi")] == \
    [f"simulasi-1-horizon-t{h}{'-utama' if h == 5 else ''}" for h in (5, 1, 2, 3, 4)] + ["simulasi-2-ikut-sinyal"]
(V1 / "hasil" / "daftar_transaksi_paper_trading.md").write_text(md_teks, encoding="utf-8")

# ================= laporan =================
judul_semua = jangkar_semua(out)
assert any(j == "11-di-luar-rq-simulasi-paper-trading-rp1-juta-per-strategi-per-bank" for _, _, j in judul_semua)
for kata in ("dibekukan", "sidik", "berkas", "pelaku", "ronde", "kueri", "beli & tahan", "kunci jawaban", "sebaran"):
    assert kata not in teks.lower() and kata not in md_teks.lower(), kata
print("=" * 78)
print("10 - README.md dan daftar transaksi dibuat otomatis dari file CSV dan log")
print("=" * 78)
print(f"README.md: {teks.count(chr(10))} baris; bagian utama {sum(1 for x in judul_semua if x[0] == 2)}, "
      f"subbagian {sum(1 for x in judul_semua if x[0] == 3)}, sub-subbagian {sum(1 for x in judul_semua if x[0] == 4)}; "
      f"tabel {sum(1 for b in teks.splitlines() if b.startswith('|---'))}; grafik {teks.count('<picture>')}")
print(f"daftar_transaksi_paper_trading.md: {md_teks.count(chr(10))} baris; "
      f"{len(trx1)} transaksi simulasi 1 dan {len(trx2)} transaksi simulasi 2")
print("Metrik dihitung ulang dari tabel_kasus.csv dan cocok dengan hasil skrip 01 dan 04: ya")
print("Nilai akhir paper trading dihitung ulang dari daftar transaksi dan cocok dengan hasil skrip 07: ya")
print("Kata yang dihindari (dibekukan, sidik, berkas, pelaku, ronde, kueri, dan lainnya) tidak ada di README: ya")
