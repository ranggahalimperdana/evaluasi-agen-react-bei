"""09 - Grafik SVG untuk README (versi terang dan gelap).

Grafik dibuat HANYA dari berkas CSV di ../hasil/data, jadi siapa pun bisa membuat ulang
grafiknya tanpa akses ke repo utama. Warna kategori memakai urutan tetap palet tervalidasi
(biru, oranye, hijau toska, kuning, magenta); teks selalu memakai warna tinta, bukan warna seri.
"""

import csv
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
                 garis_acuan=None, titik_semua=False, tik_x=None, kanan=230):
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


kinerja = {r["pelaku"]: float(r["macro_f1"]) for r in baca("ringkasan_kinerja.csv")}
horizon = baca("ketahanan_horizon.csv")
kurva = baca("paper_trading_kurva_harian.csv")
harga = baca("pergerakan_harga_bank.csv")
BLN = {"10": "Okt", "11": "Nov"}
tgl = [f"{int(r['tanggal'][8:])} {BLN[r['tanggal'][5:7]]}" for r in kurva]
tik_tgl = [i for i, r in enumerate(kurva) if i % 3 == 0 or i == len(kurva) - 1]

for mode, t in TEMA.items():
    urut = sorted([("Claude A", True), ("DeepSeek A", True), ("Momentum 5 hari", False), ("Selalu BUY", False),
                   ("Selalu HOLD", False), ("RSI", False)], key=lambda x: -kinerja[x[0]])
    grafik_batang(f"macro_f1_t5_{mode}.svg", t, "Macro-F1 pada horizon T+5 (ambang ±2%)",
                  ["Hasil sementara: 76 kasus, 26 Okt – 20 Nov 2026. Makin panjang makin baik.",
                   "Kedua agen di atas RSI dan selalu HOLD, tetapi di bawah momentum dan selalu BUY."],
                  "Batang horizontal Macro-F1: momentum 0,233; selalu BUY 0,222; Claude A 0,203; DeepSeek A 0,199; "
                  "selalu HOLD 0,170; RSI 0,169.",
                  [(n, kinerja[n], a) for n, a in urut])

    seri_h = [("Claude A", [float(r["Claude A"]) for r in horizon]),
              ("DeepSeek A", [float(r["DeepSeek A"]) for r in horizon]),
              ("Momentum 5 hari", [float(r["Momentum 5 hari"]) for r in horizon])]
    grafik_garis(f"profil_horizon_{mode}.svg", t, "Profil horizon: Macro-F1 agen kondisi A dibanding momentum",
                 ["76 kasus yang sama di setiap horizon. T+5 adalah horizon utama; T+1 – T+4 hanya eksploratif."],
                 "Garis Macro-F1 dari T+1 sampai T+5 untuk Claude A, DeepSeek A, dan momentum 5 hari; ketiganya "
                 "turun menuju T+5.",
                 [r["horizon"] for r in horizon], seri_h, 0.15, 0.40, [0.15, 0.20, 0.25, 0.30, 0.35, 0.40],
                 lambda v: id_angka(v, 2), lambda n, v: f"{n} {id_angka(v, 3)}", titik_semua=True, kanan=200)

    nama_pt = ["Claude (agen + berita)", "DeepSeek (agen + berita)", "Momentum 5 hari", "Beli & tahan (selalu BUY)", "RSI"]
    label_pt = {"Claude (agen + berita)": "Claude", "DeepSeek (agen + berita)": "DeepSeek",
                "Momentum 5 hari": "Momentum", "Beli & tahan (selalu BUY)": "Beli & tahan", "RSI": "RSI"}
    seri_pt = [(label_pt[n], [float(r[n]) for r in kurva]) for n in nama_pt]
    grafik_garis(f"paper_trading_{mode}.svg", t, "Simulasi paper trading Rp1 juta per strategi (26 Okt – 27 Nov 2026)",
                 ["Nilai harian bila semua saham dijual di harga tutup hari itu, sudah dipotong biaya.",
                  "Di luar rancangan penelitian dan bukan saran investasi."],
                 "Garis nilai portofolio harian lima strategi. Semua sempat di bawah modal awal Rp1 juta pada akhir "
                 "Oktober sampai awal November, lalu naik; DeepSeek tertinggi di akhir.",
                 tgl, seri_pt, 920_000, 1_120_000, [920_000, 960_000, 1_000_000, 1_040_000, 1_080_000, 1_120_000],
                 lambda v: f"Rp{id_angka(v / 1000)} rb",
                 lambda n, v: f"{n} Rp{id_angka(v)} ({'+' if v >= 1e6 else ''}{id_angka((v / 1e6 - 1) * 100, 1)}%)",
                 garis_acuan=(1_000_000, "Modal awal Rp1.000.000"), tik_x=tik_tgl, kanan=250)

    seri_hb = [(b, [float(r[b]) for r in harga]) for b in ("BBCA", "BBRI", "BMRI", "BBNI")]
    grafik_garis(f"pergerakan_harga_{mode}.svg", t, "Pergerakan harga tutup empat bank",
                 ["Perubahan dari harga tutup 26 Okt 2026 (%). Keempatnya turun sampai 3–4 Nov, lalu naik."],
                 "Garis perubahan harga BBCA, BBRI, BMRI, dan BBNI dari 26 Oktober sampai 27 November 2026; "
                 "BBCA naik paling kuat.",
                 tgl, seri_hb, -10, 25, [-10, -5, 0, 5, 10, 15, 20, 25],
                 lambda v: f"{'+' if v > 0 else ''}{v}%",
                 lambda n, v: f"{n} {'+' if v > 0 else ''}{id_angka(v, 1)}%",
                 garis_acuan=None, tik_x=tik_tgl, kanan=150)

print("=" * 78)
print("09 - GRAFIK SVG (terang dan gelap), dibuat hanya dari berkas CSV di hasil/data")
print("=" * 78)
for p in sorted(OUT.glob("*.svg")):
    print(f"{p.name:32} {p.stat().st_size:>7} byte")
