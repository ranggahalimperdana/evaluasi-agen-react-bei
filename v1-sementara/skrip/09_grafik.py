"""09 - Grafik SVG untuk README (versi terang dan gelap).

Grafik dibuat HANYA dari file CSV di ../hasil/data, jadi siapa pun bisa membuat ulang
grafiknya tanpa akses ke repo utama. Warna kategori memakai urutan tetap palet tervalidasi
(biru, oranye, hijau toska, kuning, magenta); teks selalu memakai warna tinta, bukan warna seri.
"""

import csv
import math
import sys
from pathlib import Path
from xml.sax.saxutils import escape

sys.dont_write_bytecode = True
V1 = Path(__file__).resolve().parent.parent
DATA, OUT = V1 / "hasil" / "data", V1 / "hasil" / "grafik"
OUT.mkdir(parents=True, exist_ok=True)

TEMA = {
    "terang": {"surface": "#ffffff", "ink": "#191919", "ink2": "#666666", "grid": "#e7e7e7", "axis": "#c2c2c2",
               "gray": "#949494", "seri": ["#257de0", "#f47230", "#00b894", "#f2a600", "#ee7fac"]},
    "gelap": {"surface": "#191919", "ink": "#efefef", "ink2": "#9c9c9c", "grid": "#303030", "axis": "#474747",
              "gray": "#707070", "seri": ["#338ced", "#e76624", "#00a888", "#d28e05", "#e24d8b"]},
}
FONT = 'system-ui, -apple-system, "Segoe UI", Roboto, sans-serif'


def baca(nama):
    with open(DATA / nama, encoding="utf-8") as f:
        return list(csv.DictReader(f))


def id_angka(x, d=0):
    s = f"{x:,.{d}f}"
    return s.replace(",", "_").replace(".", ",").replace("_", ".")


def lebar_teks(s, ukuran=12):
    return len(s) * ukuran * 0.56


class Svg:
    def __init__(self, w, h, t, judul, sub, deskripsi):
        self.w, self.h, self.t, self.el = w, h, t, []
        self.el.append(f'<rect width="{w}" height="{h}" rx="8" fill="{t["surface"]}"/>')
        self.teks(24, 32, judul, 16, t["ink"], bobot=600)
        y = 52
        for baris in sub:
            self.teks(24, y, baris, 12, t["ink2"]); y += 17
        self.judul, self.deskripsi, self.y_isi = judul, deskripsi, y + 6

    def teks(self, x, y, s, ukuran=12, warna=None, anchor="start", bobot=400):
        self.el.append(f'<text x="{x:.1f}" y="{y:.1f}" font-size="{ukuran}" font-weight="{bobot}" fill="{warna or self.t["ink"]}"'
                       f' text-anchor="{anchor}">{escape(s)}</text>')

    def garis(self, x1, y1, x2, y2, warna, tebal=1, putus=False):
        d = ' stroke-dasharray="4 4"' if putus else ""
        self.el.append(f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="{warna}" stroke-width="{tebal}"{d}/>')

    def polyline(self, pts, warna):
        p = " ".join(f"{x:.1f},{y:.1f}" for x, y in pts)
        self.el.append(f'<polyline points="{p}" fill="none" stroke="{warna}" stroke-width="2" stroke-linejoin="round" stroke-linecap="round"/>')

    def titik(self, x, y, warna):
        self.el.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="4" fill="{warna}" stroke="{self.t["surface"]}" stroke-width="2"/>')

    def legenda(self, item, y=None):
        x, y = 24, y or self.y_isi
        for nama, warna, jenis in item:
            if jenis == "garis":
                self.garis(x, y - 4, x + 16, y - 4, warna, 2)
            else:
                self.el.append(f'<rect x="{x}" y="{y - 10}" width="12" height="12" rx="2" fill="{warna}"/>')
            self.teks(x + 22, y, nama, 12, self.t["ink2"])
            x += 22 + lebar_teks(nama) + 18
        return y + 14

    def simpan(self, nama):
        isi = (f'<svg xmlns="http://www.w3.org/2000/svg" width="{self.w}" height="{self.h}" viewBox="0 0 {self.w} {self.h}"'
               f' font-family=\'{FONT}\' role="img" aria-labelledby="judul desk">'
               f'<title id="judul">{escape(self.judul)}</title><desc id="desk">{escape(self.deskripsi)}</desc>'
               + "".join(self.el) + "</svg>\n")
        (OUT / nama).write_text(isi, encoding="utf-8")


def label_ujung(svg, item, x, y_min, y_max, jarak=16):
    """Label nama + nilai di ujung kanan garis; digeser bila bertumpuk dan diberi garis penghubung."""
    item = sorted(item, key=lambda a: a[0])
    posisi = []
    for y, _, _ in item:
        posisi.append(max(y, posisi[-1] + jarak) if posisi else y)
    lebih = posisi[-1] - y_max if posisi else 0
    if lebih > 0:
        posisi = [p - lebih for p in posisi]
    for i in range(len(posisi) - 2, -1, -1):
        posisi[i] = min(posisi[i], posisi[i + 1] - jarak)
    for (y, teks, warna), py in zip(item, posisi):
        if abs(py - y) > 1.5:
            svg.garis(x + 6, y, x + 16, py, svg.t["ink2"], 1)
        svg.teks(x + 20, py + 4, teks, 12, svg.t["ink"])


def grafik_garis(nama, t, judul, sub, desk, x_label, seri, y_min, y_max, y_tik, fmt_tik, fmt_ujung,
                 garis_acuan=None, titik_semua=False, tik_x=None, kanan=230, garis_nol=False):
    w, h = 900, 470
    svg = Svg(w, h, t, judul, sub, desk)
    y_leg = svg.legenda([(n, t["seri"][i], "garis") for i, (n, _) in enumerate(seri)])
    kiri, atas, bawah = 72, y_leg + 22, h - 46
    lebar = w - kiri - kanan
    sx = lambda i: kiri + i * lebar / (len(x_label) - 1)
    sy = lambda v: bawah - (v - y_min) / (y_max - y_min) * (bawah - atas)
    for v in y_tik:
        svg.garis(kiri, sy(v), kiri + lebar, sy(v), t["grid"])
        svg.teks(kiri - 8, sy(v) + 4, fmt_tik(v), 11, t["ink2"], "end")
    svg.garis(kiri, bawah, kiri + lebar, bawah, t["axis"])
    if garis_nol and y_min < 0 < y_max:
        svg.garis(kiri, sy(0), kiri + lebar, sy(0), t["axis"])
    for i in (tik_x or range(len(x_label))):
        svg.teks(sx(i), bawah + 18, x_label[i], 11, t["ink2"], "middle")
    if garis_acuan:
        v, teks = garis_acuan
        svg.garis(kiri, sy(v), kiri + lebar, sy(v), t["ink2"], 1, putus=True)
        svg.teks(kiri + lebar - 6, sy(v) - 6, teks, 11, t["ink2"], "end")
    ujung = []
    for i, (n, nilai) in enumerate(seri):
        warna = t["seri"][i]
        pts = [(sx(j), sy(v)) for j, v in enumerate(nilai)]
        svg.polyline(pts, warna)
        for j, (x, y) in enumerate(pts):
            if titik_semua or j == len(pts) - 1:
                svg.titik(x, y, warna)
        ujung.append((pts[-1][1], fmt_ujung(n, nilai[-1]), warna))
    label_ujung(svg, ujung, kiri + lebar, atas, bawah)
    svg.simpan(nama)


def grafik_batang(nama, t, judul, sub, desk, data):
    """Batang horizontal berurutan; agen = warna aksen, baseline = abu-abu (bentuk penekanan)."""
    w, tinggi_baris = 900, 34
    h = 150 + tinggi_baris * len(data) + 30
    svg = Svg(w, h, t, judul, sub, desk)
    y_leg = svg.legenda([("Agen ReAct (kondisi A)", t["seri"][0], "kotak"), ("Baseline", t["gray"], "kotak")])
    kiri, kanan_maks, atas = 200, w - 120, y_leg + 26
    v_maks = 0.30
    sx = lambda v: kiri + v / v_maks * (kanan_maks - kiri)
    bawah = atas + tinggi_baris * len(data)
    for v in (0, 0.1, 0.2, 0.3):
        svg.garis(sx(v), atas - 6, sx(v), bawah, t["grid"])
        svg.teks(sx(v), bawah + 18, id_angka(v, 1), 11, t["ink2"], "middle")
    for i, (nama_p, nilai, agen) in enumerate(data):
        yc = atas + i * tinggi_baris + tinggi_baris / 2
        x0, x1, tb = sx(0), sx(nilai), 20
        r = 4
        warna = t["seri"][0] if agen else t["gray"]
        svg.el.append(f'<path d="M{x0:.1f},{yc - tb / 2:.1f} H{x1 - r:.1f} Q{x1:.1f},{yc - tb / 2:.1f} {x1:.1f},{yc - tb / 2 + r:.1f}'
                      f' V{yc + tb / 2 - r:.1f} Q{x1:.1f},{yc + tb / 2:.1f} {x1 - r:.1f},{yc + tb / 2:.1f} H{x0:.1f} Z" fill="{warna}"/>')
        svg.teks(kiri - 12, yc + 4, nama_p, 12, t["ink"], "end", 600 if agen else 400)
        svg.teks(x1 + 8, yc + 4, id_angka(nilai, 3), 12, t["ink"])
    svg.garis(sx(0), atas - 6, sx(0), bawah, t["axis"])
    svg.simpan(nama)


def grafik_per_bank(nama, t, judul, sub, desk, x_label, panel, seri_nama, y_min, y_max, y_tik, fmt_tik, tik_x):
    """Grafik kecil berganda 2 x 2: satu panel per bank, skala sumbu-y sama untuk semua panel."""
    w, h = 900, 740
    svg = Svg(w, h, t, judul, sub, desk)
    y_leg = svg.legenda([(n, t["seri"][i], "garis") for i, n in enumerate(seri_nama)])
    atas0, kiri0, lebar_p, tinggi_p, jarak_x, jarak_y = y_leg + 20, 70, 350, 255, 100, 60
    for k, (bank, seri) in enumerate(panel):
        kol, bar_ = k % 2, k // 2
        kiri = kiri0 + kol * (lebar_p + jarak_x)
        atas = atas0 + bar_ * (tinggi_p + jarak_y) + 22
        bawah = atas + tinggi_p - 22
        sx = lambda i, kiri=kiri: kiri + i * lebar_p / (len(x_label) - 1)
        sy = lambda v, atas=atas, bawah=bawah: bawah - (v - y_min) / (y_max - y_min) * (bawah - atas)
        svg.teks(kiri, atas - 10, bank, 13, t["ink"], bobot=600)
        for v in y_tik:
            svg.garis(kiri, sy(v), kiri + lebar_p, sy(v), t["grid"])
            svg.teks(kiri - 8, sy(v) + 4, fmt_tik(v), 11, t["ink2"], "end")
        svg.garis(kiri, bawah, kiri + lebar_p, bawah, t["axis"])
        for i in tik_x:
            svg.teks(sx(i), bawah + 17, x_label[i], 11, t["ink2"], "middle")
        svg.garis(kiri, sy(1_000_000), kiri + lebar_p, sy(1_000_000), t["ink2"], 1, putus=True)
        for i, nilai in enumerate(seri):
            pts = [(sx(j), sy(v)) for j, v in enumerate(nilai)]
            svg.polyline(pts, t["seri"][i])
            svg.titik(*pts[-1], t["seri"][i])
    svg.simpan(nama)


kinerja = {r["nama"]: float(r["macro_f1"]) for r in baca("ringkasan_kinerja.csv")}
horizon = baca("ketahanan_horizon.csv")
kurva = baca("paper_trading_kurva_harian.csv")
kurva_bank = baca("paper_trading_kurva_per_bank.csv")
harga = baca("pergerakan_harga_bank.csv")
pt = {r["strategi"]: r for r in baca("paper_trading_ringkasan.csv")}
pt_h = {(r["horizon"], r["strategi"]): r for r in baca("paper_trading_horizon_ringkasan.csv")}
BLN = {"10": "Okt", "11": "Nov"}
tgl = [f"{int(r['tanggal'][8:])} {BLN[r['tanggal'][5:7]]}" for r in kurva]
tik_tgl = [i for i, r in enumerate(kurva) if i % 3 == 0 or i == len(kurva) - 1]
BANK = ("BBCA", "BBRI", "BMRI", "BBNI")
HZ = ["T+1", "T+2", "T+3", "T+4", "T+5"]


def tanda(v, d=1):
    """+1,2% / −1,2% / 0% dengan tanda minus yang benar."""
    if round(v, d) == 0:
        return "0%"
    return ("+" if v > 0 else "−") + id_angka(abs(v), d) + "%"


def gabung(daftar):
    return daftar[0] if len(daftar) == 1 else ", ".join(daftar[:-1]) + " dan " + daftar[-1]


# Teks grafik dihitung dari data, jadi tidak ada angka yang diketik tangan.
NAMA_BL = {"RSI": "RSI", "Momentum 5 hari": "momentum", "Selalu BUY": "selalu BUY", "Selalu HOLD": "selalu HOLD"}
agen_min, agen_maks = min(kinerja["Claude A"], kinerja["DeepSeek A"]), max(kinerja["Claude A"], kinerja["DeepSeek A"])
bl_bawah = [NAMA_BL[n] for n in sorted(NAMA_BL, key=lambda n: kinerja[n]) if kinerja[n] < agen_min]
bl_atas = [NAMA_BL[n] for n in sorted(NAMA_BL, key=lambda n: -kinerja[n]) if kinerja[n] > agen_maks]
assert len(bl_bawah) + len(bl_atas) == 4 and bl_bawah and bl_atas
urut_f1 = sorted(["Claude A", "DeepSeek A", *NAMA_BL], key=lambda n: -kinerja[n])

NAMA_PT = ["Claude A (agen + berita)", "DeepSeek A (agen + berita)", "Momentum 5 hari", "Selalu BUY", "RSI"]
LABEL_PT = {"Claude A (agen + berita)": "Claude A", "DeepSeek A (agen + berita)": "DeepSeek A",
            "Momentum 5 hari": "Momentum", "Selalu BUY": "Selalu BUY", "RSI": "RSI"}
rsi_tidak_beli = [b for b in BANK if pt["RSI"][f"transaksi_{b}"] == "0"]
naik_bank = max(BANK, key=lambda b: float(harga[-1][b]))
akhir_gab = {n: float(kurva[-1][n]) for n in NAMA_PT}
pernah_rugi = [LABEL_PT[n] for n in NAMA_PT if min(float(r[n]) for r in kurva) < 4_000_000]
puncak = LABEL_PT[max(NAMA_PT, key=lambda n: akhir_gab[n])]
ret_h = {n: [float(pt_h[(h, n)]["return_gabungan_persen"]) for h in HZ] for n in NAMA_PT}
bh = float(pt["Selalu BUY"]["return_gabungan_persen"])
semua_h = [v for n in NAMA_PT for v in ret_h[n]] + [bh, 0.0]
y_min_h, y_max_h = 2 * math.floor(min(semua_h) / 2), 2 * math.ceil(max(semua_h) / 2 + 0.25)
terendah_harga = {b: min(range(1, len(harga)), key=lambda i: float(harga[i][b])) for b in BANK}
assert all(harga[i]["tanggal"][5:7] == "11" for i in terendah_harga.values())
hari_terendah = sorted({str(int(harga[i]["tanggal"][8:])) for i in terendah_harga.values()}, key=int)

for mode, t in TEMA.items():
    grafik_batang(f"macro_f1_t5_{mode}.svg", t, "Macro-F1 pada horizon T+5 (ambang ±2%)",
                  ["Hasil sementara: 76 kasus, 26 Okt – 20 Nov 2026. Makin panjang makin baik.",
                   f"Kedua agen di atas {gabung(bl_bawah)}, tetapi di bawah {gabung(bl_atas)}."],
                  "Batang horizontal Macro-F1: " + "; ".join(f"{NAMA_BL.get(n, n)} {id_angka(kinerja[n], 3)}" for n in urut_f1) + ".",
                  [(n, kinerja[n], n in ("Claude A", "DeepSeek A")) for n in urut_f1])

    seri_h = [(n, [float(r[n]) for r in horizon]) for n in ("Claude A", "DeepSeek A", "Momentum 5 hari")]
    grafik_garis(f"profil_horizon_{mode}.svg", t, "Profil horizon: Macro-F1 agen kondisi A dibanding momentum",
                 ["76 kasus yang sama di setiap horizon. T+5 adalah horizon utama; T+1 – T+4 hanya eksploratif."],
                 "Garis Macro-F1 dari T+1 sampai T+5: " + "; ".join(
                     f"{n} " + ", ".join(id_angka(v, 3) for v in nilai) for n, nilai in seri_h) + ".",
                 [r["horizon"] for r in horizon], seri_h, 0.15, 0.40, [0.15, 0.20, 0.25, 0.30, 0.35, 0.40],
                 lambda v: id_angka(v, 2), lambda n, v: f"{n} {id_angka(v, 3)}", titik_semua=True, kanan=200)

    grafik_garis(f"paper_trading_horizon_{mode}.svg", t,
                 "Simulasi per horizon: return gabungan empat bank (modal Rp4 juta per strategi)",
                 ["BUY di hari T: beli di harga buka T+1, jual di harga tutup T+h. T+5 adalah horizon utama.",
                  "Rp1 juta per strategi per bank, sudah dipotong biaya. Di luar rancangan penelitian; bukan saran investasi."],
                 "Garis return gabungan per horizon: " + "; ".join(
                     f"{LABEL_PT[n]} " + ", ".join(tanda(v) for v in ret_h[n]) for n in NAMA_PT)
                 + f". Garis putus-putus = buy & hold pada simulasi ikut sinyal, {tanda(bh)}.",
                 HZ, [(LABEL_PT[n], ret_h[n]) for n in NAMA_PT], y_min_h, y_max_h,
                 list(range(y_min_h, y_max_h + 1, 2)), lambda v: tanda(v, 0), lambda n, v: f"{n} {tanda(v)}",
                 garis_acuan=(bh, f"Buy & hold 27 Okt – 27 Nov: {tanda(bh)}"), titik_semua=True, kanan=170, garis_nol=True)

    panel = []
    for b in BANK:
        baris_b = [r for r in kurva_bank if r["bank"] == b]
        panel.append((b, [[float(r[n]) for r in baris_b] for n in NAMA_PT]))
    grafik_per_bank(f"paper_trading_per_bank_{mode}.svg", t,
                    "Simulasi ikut sinyal: Rp1 juta per strategi di setiap bank (26 Okt – 27 Nov 2026)",
                    ["Setiap bank dihitung terpisah dengan modal Rp1 juta (garis putus-putus). Nilai harian bila saham dijual",
                     "di harga tutup, sudah dipotong biaya. Skala sumbu sama di keempat panel. Selalu BUY = buy & hold.",
                     "Di luar rancangan penelitian; bukan saran investasi."],
                    f"Empat panel, satu per bank, berisi garis nilai harian lima strategi dengan modal Rp1 juta. "
                    f"Kenaikan terbesar ada di {naik_bank}"
                    + (f"; RSI tidak pernah membeli {gabung(rsi_tidak_beli)}." if rsi_tidak_beli else "."),
                    tgl, panel, [LABEL_PT[n] for n in NAMA_PT], 880_000, 1_240_000,
                    [900_000, 1_000_000, 1_100_000, 1_200_000], lambda v: f"Rp{id_angka(v / 1e6, 1)} jt",
                    [0, 9, 15, 24])

    seri_pt = [(LABEL_PT[n], [float(r[n]) for r in kurva]) for n in NAMA_PT]
    grafik_garis(f"paper_trading_gabungan_{mode}.svg", t,
                 "Simulasi ikut sinyal, gabungan empat bank: modal Rp4 juta per strategi (26 Okt – 27 Nov 2026)",
                 ["Jumlah nilai harian keempat bank (Rp1 juta per bank), bila saham dijual di harga tutup, sudah dipotong biaya.",
                  "Selalu BUY = buy & hold. Di luar rancangan penelitian dan bukan saran investasi."],
                 f"Garis nilai gabungan harian lima strategi dengan modal Rp4 juta. Yang sempat di bawah modal: "
                 f"{gabung(pernah_rugi)}. Nilai akhir tertinggi: {puncak}.",
                 tgl, seri_pt, 3_600_000, 4_600_000,
                 [3_600_000, 3_800_000, 4_000_000, 4_200_000, 4_400_000, 4_600_000],
                 lambda v: f"Rp{id_angka(v / 1e6, 1)} jt",
                 lambda n, v: f"{n} Rp{id_angka(v)} ({tanda((v / 4e6 - 1) * 100)})",
                 garis_acuan=(4_000_000, "Modal awal Rp4.000.000"), tik_x=tik_tgl, kanan=250)

    seri_hb = [(b, [float(r[b]) for r in harga]) for b in BANK]
    grafik_garis(f"pergerakan_harga_{mode}.svg", t, "Pergerakan harga tutup empat bank",
                 [f"Perubahan dari harga tutup 26 Okt 2026 (%). Titik terendah keempatnya ada di "
                  f"{gabung(hari_terendah)} Nov, lalu naik."],
                 "Garis perubahan harga dari 26 Oktober sampai 27 November 2026: " + "; ".join(
                     f"{b} {tanda(float(harga[-1][b]))}" for b in BANK) + f". Kenaikan terbesar: {naik_bank}.",
                 tgl, seri_hb, -10, 25, [-10, -5, 0, 5, 10, 15, 20, 25],
                 lambda v: tanda(v, 0), lambda n, v: f"{n} {tanda(v)}",
                 garis_acuan=None, tik_x=tik_tgl, kanan=150, garis_nol=True)

print("=" * 78)
print("09 - GRAFIK SVG (terang dan gelap), dibuat hanya dari file CSV di hasil/data")
print("=" * 78)
for p in sorted(OUT.glob("*.svg")):
    print(f"{p.name:32} {p.stat().st_size:>7} byte")
