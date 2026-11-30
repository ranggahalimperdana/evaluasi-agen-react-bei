"""Fungsi bersama untuk semua skrip evaluasi sementara (v1).

Data masukan hanya DIBACA dari salinan repo penelitian utama (privat), yang lokasinya
diatur lewat variabel lingkungan REPO_UTAMA. Tidak ada berkas di repo utama yang
ditulis atau diubah. Semua keluaran ditulis ke folder ../hasil.

Rumus label, skor, baseline, dan klaim numerik diambil dari ../rumus/evaluasi, yaitu
salinan persis berkas di repo utama yang hash SHA-256-nya tercatat di praregistrasi
(preregistration/live_prereg.json, 26 Oktober 2026).
"""

import datetime as dt
import hashlib
import json
import os
import platform
import subprocess
import sys
from pathlib import Path

sys.dont_write_bytecode = True
SKRIP = Path(__file__).resolve().parent
V1 = SKRIP.parent
sys.path.insert(0, str(V1 / "rumus"))
from evaluasi import inti, klaim_numerik, pembanding  # noqa: E402,F401

REPO_UTAMA = Path(os.environ.get("REPO_UTAMA", V1.parent.parent / "idx-stock-ai-agent-research")).resolve()
RESMI = REPO_UTAMA / "hasil_live" / "resmi"
SNAPSHOT = REPO_UTAMA / "snapshot_harian"
DATA = V1 / "hasil" / "data"

BANK = ("BBCA", "BBRI", "BMRI", "BBNI")
MODEL = ("claude", "deepseek")
KONDISI = ("agen_berita", "agen_tanpa_berita", "alur_tetap")
KODE = {"agen_berita": "A", "agen_tanpa_berita": "B", "alur_tetap": "C"}
NAMA_MODEL = {"claude": "Claude", "deepseek": "DeepSeek"}
TIDAK_VALID = inti.TIDAK_VALID

BATAS_DATA = "2026-11-27"      # data run resmi terakhir yang dipakai v1
BATAS_LABEL = "2026-11-20"     # tanggal terakhir yang label T+5-nya sudah lengkap per 27 Nov
SNAPSHOT_HARGA = "2026-11-27"  # data harga yang dipakai; BUKAN data harga final (diambil setelah 11 Des)
WIB = dt.timezone(dt.timedelta(hours=7))


def prereg() -> dict:
    return json.load(open(REPO_UTAMA / "preregistration" / "live_prereg.json", encoding="utf-8"))


def tanggal_resmi(batas: str = BATAS_DATA) -> list[str]:
    """Tanggal periode resmi yang sudah punya hasil run, sampai `batas`."""
    ada = {p.name for p in RESMI.iterdir() if p.is_dir()}
    return [t for t in prereg()["periode"]["tanggal"] if t in ada and t <= batas]


def tanggal_hilang(batas: str = BATAS_DATA) -> list[str]:
    ada = {p.name for p in RESMI.iterdir() if p.is_dir()}
    return [t for t in prereg()["periode"]["tanggal"] if t not in ada and t <= batas]


def tanggal_u2(batas: str = BATAS_DATA) -> list[str]:
    return [t for t in prereg()["ulangan"]["u2_tanggal"] if t in tanggal_resmi(batas)]


def hari_bursa() -> list[str]:
    """Hari bursa resmi: hari kerja dikurangi libur di kalender_bursa.json."""
    kal = json.load(open(REPO_UTAMA / "kalender_bursa.json", encoding="utf-8"))
    libur = {x["tanggal"] for x in kal["libur"]}
    hari, d = [], dt.date.fromisoformat(kal["periode"]["mulai"])
    akhir = dt.date.fromisoformat(kal["periode"]["akhir"])
    while d <= akhir:
        if d.weekday() < 5 and d.isoformat() not in libur:
            hari.append(d.isoformat())
        d += dt.timedelta(days=1)
    return hari


def muat_run(t: str, b: str, m: str, kd: str, u: int = 1) -> dict:
    return json.load(open(RESMI / t / f"{b}_{m}_{kd}_u{u}.json", encoding="utf-8"))


def keputusan(run: dict) -> str:
    return run["keputusan"]["recommendation"] if run["status"] == "valid" else TIDAK_VALID


def snapshot(t: str) -> dict:
    return json.load(open(SNAPSHOT / f"{t}.json", encoding="utf-8"))


def bar_harga() -> dict:
    """{bank: {tanggal: bar}} dari snapshot SNAPSHOT_HARGA (Open/Close sudah disesuaikan yfinance)."""
    s = snapshot(SNAPSHOT_HARGA)
    return {b: {x["Date"][:10]: x for x in s["isi"][b]["harga"]["bar_mentah"]} for b in BANK}


def harga_tutup() -> dict:
    return {b: {t: x["Close"] for t, x in bars.items()} for b, bars in bar_harga().items()}


def rsi(t: str) -> dict:
    s = snapshot(t)
    return {b: s["isi"][b]["harga"]["indikator"]["rsi_14"] for b in BANK}


def tulis_csv(nama: str, kolom: list[str], baris: list[dict]) -> Path:
    import csv
    DATA.mkdir(parents=True, exist_ok=True)
    jalur = DATA / nama
    with open(jalur, "w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=kolom, lineterminator="\n")
        w.writeheader()
        for r in baris:
            w.writerow({k: r.get(k, "") for k in kolom})
    return jalur


def _sha256_berkas(jalur: Path) -> str:
    return hashlib.sha256(jalur.read_bytes().replace(b"\r\n", b"\n")).hexdigest()


def hash_masukan() -> tuple[str, int]:
    """Satu hash SHA-256 untuk semua berkas masukan yang dibaca v1, plus jumlah berkasnya."""
    berkas = []
    for t in tanggal_resmi():
        berkas += sorted((RESMI / t).glob("*.json"))
        if (SNAPSHOT / f"{t}.json").exists():
            berkas.append(SNAPSHOT / f"{t}.json")
    berkas += [REPO_UTAMA / "kalender_bursa.json", REPO_UTAMA / "preregistration" / "live_prereg.json"]
    h = hashlib.sha256()
    for p in berkas:
        h.update(str(p.relative_to(REPO_UTAMA)).replace("\\", "/").encode())
        h.update(_sha256_berkas(p).encode())
    return h.hexdigest(), len(berkas)


def kepala(judul: str) -> None:
    """Cetak keterangan run: kapan, data apa, dan rumus apa. Ini bagian dari bukti di log."""
    try:
        commit = subprocess.run(["git", "-C", str(REPO_UTAMA), "rev-parse", "HEAD"],
                                capture_output=True, text=True, check=True).stdout.strip()
    except Exception:  # noqa: BLE001
        commit = "tidak diketahui"
    nilai_hash, n = hash_masukan()
    print("=" * 78)
    print(judul)
    print("=" * 78)
    print(f"Dijalankan          : {dt.datetime.now(WIB):%Y-%m-%d %H:%M:%S} WIB (Python {platform.python_version()})")
    print(f"Commit repo utama   : {commit}")
    print(f"Hash data input     : {nilai_hash} ({n} file, hanya dibaca)")
    for f in ("inti.py", "pembanding.py", "klaim_numerik.py"):
        print(f"Hash rumus {f:18}: {_sha256_berkas(V1 / 'rumus' / 'evaluasi' / f)}")
    print(f"Batas data / label  : run s.d. {BATAS_DATA}; label T+5 s.d. {BATAS_LABEL}; harga dari snapshot {SNAPSHOT_HARGA}")
    print("-" * 78)


def persen(x: float, d: int = 1) -> str:
    return f"{x * 100:.{d}f}%".replace(".", ",")


def angka(x: float, d: int = 3) -> str:
    return f"{x:.{d}f}".replace(".", ",")
