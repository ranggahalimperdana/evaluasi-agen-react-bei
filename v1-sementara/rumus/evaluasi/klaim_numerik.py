"""evaluasi/klaim_numerik.py — klaim numerik di narasi (evaluasi/rubrik_rq4.md bagian 2).

Luring dan murni: menerima teks narasi dan keluaran alat satu run, lalu memberi
status setiap angka di narasi. Dipanggil penghitung tahap 1.

APA YANG DIHITUNG (bagian 2.1)
    Setiap angka yang ditulis dengan digit adalah satu klaim, KECUALI penunjuk waktu
    (tanggal, tahun, bulan, kuartal, semester, jam, lama periode, penanda horizon),
    nomor urut di awal butir, angka yang menjadi bagian nama indikator (RSI-14,
    SMA-20, ATR(14), "RSI 14"), angka yang menempel di dalam kata atau nama field
    (high_3mo), dan angka 1 pada penulisan rasio "1:1,8".

CARA MEMBACA (bagian 2.2)
    Titik dan koma bisa ribuan atau desimal. "6.100" dibaca dua tafsiran (6100 dan
    6,1); "27,78" dan "27.78" desimal; "74.796.300" ribuan; "6.267,88" pemisah
    terakhir desimal. Tanda + dan - diabaikan (nilai mutlak). Satuan besar (ribu,
    juta, miliar, triliun, K, M, T, ...) dikalikan; tafsiran tanpa pengali tetap ada.
    Klaim cocok bila SALAH SATU tafsirannya cocok.

STATUS (bagian 2.4), diperiksa berurutan
    cocok langsung     |x - |v|| <= 0,5 x 10^(-d) (dikali pengali), v nilai alat,
                       d = jumlah desimal yang ditulis; ditambah 1e-9 relatif
    turunan sederhana  |a - b|, a / b, |a - b| / b x 100, atau a / b x 100 dari dua
                       nilai di KELUARAN YANG SAMA (satu keluaran get_stock_data atau
                       satu artikel search_news), toleransi yang sama
    tidak ditemukan    selain itu

"Cocok" tidak berarti benar dan "tidak ditemukan" tidak berarti mengarang
(rubrik_rq4.md bagian 6): bilangan bulat kecil bisa cocok secara kebetulan.
"""

import bisect
import json
import math
import re
from collections import Counter
from dataclasses import dataclass

STATUS_LANGSUNG = "cocok langsung"
STATUS_TURUNAN = "turunan sederhana"
STATUS_TIDAK = "tidak ditemukan"
URUTAN_STATUS = (STATUS_LANGSUNG, STATUS_TURUNAN, STATUS_TIDAK)
EPS_RELATIF = 1e-9
ALAT_DIHITUNG = ("get_stock_data", "search_news")  # get_historical_context tidak (bagian 2.3)
TERSERING = 10

_I = re.IGNORECASE
_BULAN = ("januari|februari|maret|april|mei|juni|juli|agustus|september|oktober|november|desember|"
          "january|february|march|may|june|july|august|october|december|"
          "agust|sept|jan|feb|mar|apr|jun|jul|agu|agt|ags|aug|sep|okt|oct|nov|des|dec")

# Pola yang BUKAN klaim: (pola, nomor grup yang dibuang; 0 = seluruh cocokan).
_BUKAN_KLAIM = (
    # penunjuk waktu: tanggal ISO (dengan jam), tanggal bergaris miring, nama bulan
    (re.compile(r"\d{4}-\d{1,2}-\d{1,2}(?:[T ]\d{1,2}:\d{2}(?::\d{2}(?:\.\d+)?)?"
                r"(?:Z|[+-]\d{2}:?\d{2})?)?"), 0),
    (re.compile(r"(?<![\d.,])\d{1,2}/\d{1,2}(?:/\d{2,4})?(?!\d)"), 0),
    (re.compile(r"(?<![\d.,])\d{1,2}[.\-]\d{1,2}[.\-]\d{4}(?!\d)"), 0),
    (re.compile(rf"(?<![\d.,])\d{{1,2}}\s+(?:{_BULAN})\b\.?(?:\s+\d{{4}}(?!\d))?", _I), 0),
    (re.compile(rf"\b(?:{_BULAN})\b\.?\s+\d{{4}}(?!\d)", _I), 0),
    (re.compile(rf"\b(?:{_BULAN})\b\.?\s+\d{{1,2}}(?!\d)(?:,?\s+\d{{4}}(?!\d))?", _I), 0),
    # kuartal, semester, paruh tahun
    (re.compile(r"\b[QHK]\s?[1-4](?!\d)"), 0),
    (re.compile(r"\b(?:kuartal|triwulan|kuarter|quarter|semester|caturwulan)\s*(?:ke-?\s*)?[1-4](?!\d)", _I), 0),
    (re.compile(r"(?<![\d.,])[1-4]\s?[QH](?:\s?\d{2,4})?(?!\w)"), 0),
    # jam
    (re.compile(r"\b(?:pukul|pkl\.?|jam)\s*\d{1,2}[.:]\d{2}(?!\d)", _I), 0),
    (re.compile(r"(?<![\d.,])\d{1,2}[.:]\d{2}\s*(?:WIB|WITA|WIT)\b"), 0),
    # lama periode
    (re.compile(r"(?<![\d.,])\d+(?:[.,]\d+)?\s*-?\s*(?:hari\s+bursa|hari|minggu|pekan|bulan|bln|tahun|thn|"
                r"sesi|jam|menit|trading\s+days?|days?|weeks?|months?|years?|mo|yrs?)\b", _I), 0),
    # penanda horizon
    (re.compile(r"\bT\s*[+\-−]\s*\d+(?!\d)"), 0),
    # nomor urut di awal butir: awal teks, awal baris, atau sesudah titik dua / titik koma
    (re.compile(r"(?:\A|(?<=[\n:;]))[ \t]*(?:[-*•][ \t]*)?(?:\(\d{1,2}\)|\d{1,2}[.)])(?=\s)"), 0),
    (re.compile(r"\bke-\d+(?!\d)", _I), 0),
    # nama indikator: hanya angkanya yang dibuang
    (re.compile(r"\b(?:RSI|SMA|EMA|MA|ATR)\s?[-‐–]\s?(\d+)"), 1),
    (re.compile(r"\b(?:RSI|SMA|EMA|MA|ATR)\s?\(\s?(\d+)\s?\)"), 1),
    (re.compile(r"\b(?:RSI|ATR)\s+(14)(?!\d|[.,]\d)"), 1),  # "RSI 14,5" tetap klaim
    (re.compile(r"\bSMA\s+(20)(?!\d|[.,]\d)"), 1),
)

_TOKEN = re.compile(r"(?<!\d)\d+(?:[.,]\d+)*(?!\d)")
_AWALAN_MATA_UANG = {"rp", "idr", "usd", "us"}
_AKHIRAN_BOLEH = {"x", "X", "rb", "jt", "K", "M", "T", "bn", "mn"}
_PENGALI = (
    (re.compile(r"\s*(?:ribu|rb)(?![A-Za-z])", _I), (1e3,)),
    (re.compile(r"\s*(?:juta|jt)(?![A-Za-z])", _I), (1e6,)),
    (re.compile(r"\s*(?:miliar|milyar)(?![A-Za-z])", _I), (1e9,)),
    (re.compile(r"\s*(?:triliun|trillion)(?![A-Za-z])", _I), (1e12,)),
    (re.compile(r"\s*thousand(?![A-Za-z])", _I), (1e3,)),
    (re.compile(r"\s*(?:million|mn)(?![A-Za-z])", _I), (1e6,)),
    (re.compile(r"\s*(?:billion|bn)(?![A-Za-z])", _I), (1e9,)),
    (re.compile(r"\s?K(?![A-Za-z+\-−])"), (1e3,)),
    (re.compile(r"\s?M(?![A-Za-z+\-−])"), (1e6, 1e9)),  # "M" dua tafsiran: juta dan miliar
    (re.compile(r"\s?T(?![A-Za-z+\-−])"), (1e12,)),
)


@dataclass(frozen=True)
class Angka:
    """Satu angka di teks yang dihitung sebagai klaim, beserta semua tafsirannya."""

    teks: str
    mulai: int
    akhir: int
    tafsiran: tuple[tuple[float, int, float], ...]  # (nilai, desimal tertulis, pengali)


@dataclass(frozen=True)
class NilaiAlat:
    nilai: float
    label: str
    kelompok: int  # satu keluaran get_stock_data atau satu artikel search_news
    posisi: int    # satu field atau satu angka; tafsiran berbeda dari satu angka berbagi posisi


@dataclass(frozen=True)
class Klaim:
    urutan: int
    teks: str
    tafsiran: str
    status: str
    sumber: str
    konteks: str


# --- membaca angka --------------------------------------------------------------------

def _grup_ribuan(grup: list[str]) -> bool:
    return 1 <= len(grup[0]) <= 3 and all(len(g) == 3 for g in grup[1:])


def tafsiran_angka(teks: str) -> list[tuple[float, int]]:
    """Semua tafsiran (nilai, jumlah desimal tertulis) dari satu angka (bagian 2.2)."""
    titik, koma = teks.count("."), teks.count(",")
    if not titik and not koma:
        return [(float(teks), 0)]
    if titik and koma:
        desimal = "." if teks.rfind(".") > teks.rfind(",") else ","
        ribuan = "," if desimal == "." else "."
        bulat, _, pecahan = teks.rpartition(desimal)
        grup = bulat.split(ribuan)
        if desimal in bulat or not _grup_ribuan(grup):
            return []
        return [(float("".join(grup) + "." + pecahan), len(pecahan))]
    bagian = teks.split("." if titik else ",")
    if len(bagian) == 2:
        depan, belakang = bagian
        hasil = []
        if len(belakang) == 3 and 1 <= len(depan) <= 3:
            hasil.append((float(depan + belakang), 0))
        hasil.append((float(depan + "." + belakang), len(belakang)))
        return hasil
    return [(float("".join(bagian)), 0)] if _grup_ribuan(bagian) else []


def _rentang_bukan_klaim(teks: str) -> list[tuple[int, int]]:
    rentang = []
    for pola, grup in _BUKAN_KLAIM:
        for m in pola.finditer(teks):
            rentang.append(m.span(grup))
    return rentang


def _huruf_sebelum(teks: str, i: int) -> str:
    j = i
    while j > 0 and (teks[j - 1].isalpha() or teks[j - 1] == "_"):
        j -= 1
    return teks[j:i]


def _huruf_sesudah(teks: str, i: int) -> str:
    j = i
    while j < len(teks) and (teks[j].isalpha() or teks[j] == "_"):
        j += 1
    return teks[i:j]


def _pengali(teks: str, akhir: int) -> tuple[float, ...]:
    sisa = teks[akhir:akhir + 16]
    for pola, nilai in _PENGALI:
        if pola.match(sisa):
            return nilai
    return ()


def angka_klaim(teks: str) -> list[Angka]:
    """Angka di teks yang dihitung sebagai klaim (bagian 2.1), urut kemunculan."""
    teks = teks or ""
    bukan = _rentang_bukan_klaim(teks)
    hasil = []
    for m in _TOKEN.finditer(teks):
        a, b = m.span()
        if any(a < akhir and mulai < b for mulai, akhir in bukan):
            continue
        sebelum, sesudah = _huruf_sebelum(teks, a), _huruf_sesudah(teks, b)
        if sebelum and sebelum.lower() not in _AWALAN_MATA_UANG:
            continue  # menempel di dalam kata atau nama field
        if sesudah and sesudah not in _AKHIRAN_BOLEH:
            continue
        token = m.group()
        if token == "1" and re.match(r"\s*:\s*\d", teks[b:]):
            continue  # "1:1,8": penulisan rasio
        pengali = _pengali(teks, b)
        if (re.fullmatch(r"\d{4}", token) and 1990 <= int(token) <= 2035 and not pengali
                and not re.match(r"\s*%", teks[b:]) and not sebelum):
            continue  # tahun
        dasar = tafsiran_angka(token)
        tafsiran = [(x, d, 1.0) for x, d in dasar] + [(x, d, p) for x, d in dasar for p in pengali]
        hasil.append(Angka(teks=token, mulai=a, akhir=b, tafsiran=tuple(tafsiran)))
    return hasil


# --- kumpulan nilai alat (bagian 2.3) -----------------------------------------------------

def _angka_json(nilai, jalur: str = ""):
    if isinstance(nilai, bool):
        return
    if isinstance(nilai, (int, float)):
        if math.isfinite(nilai):
            yield jalur, float(nilai)
    elif isinstance(nilai, dict):
        for k, v in nilai.items():
            if k in ("date", "ticker"):
                continue
            yield from _angka_json(v, f"{jalur}.{k}" if jalur else str(k))
    elif isinstance(nilai, list):
        for i, v in enumerate(nilai):
            yield from _angka_json(v, f"{jalur}[{i}]")


def _json(teks):
    try:
        return json.loads(teks)
    except (TypeError, ValueError):
        return None


def _teks_nilai(v: float) -> str:
    return str(int(v)) if float(v).is_integer() else repr(v)


def kumpulan_nilai(keluaran_alat) -> list[NilaiAlat]:
    """Nilai angka dari keluaran get_stock_data (tanpa error) dan artikel search_news."""
    hasil, kelompok, posisi = [], 0, 0
    nomor = {nama: 0 for nama in ALAT_DIHITUNG}
    for nama, isi in keluaran_alat:
        if nama not in ALAT_DIHITUNG:
            continue
        nomor[nama] += 1
        data = _json(isi)
        if nama == "get_stock_data":
            if not isinstance(data, dict) or "error" in data:
                continue
            kelompok += 1
            for jalur, v in _angka_json(data):
                posisi += 1
                hasil.append(NilaiAlat(v, f"get_stock_data #{nomor[nama]} {jalur} = {_teks_nilai(v)}",
                                       kelompok, posisi))
            continue
        if not isinstance(data, list):
            continue
        for i, artikel in enumerate(data, 1):
            if not isinstance(artikel, dict) or "status" in artikel or "error" in artikel:
                continue
            kelompok += 1
            for bidang in ("title", "body"):
                for angka in angka_klaim(str(artikel.get(bidang) or "")):
                    posisi += 1
                    for x, _d, p in angka.tafsiran:
                        hasil.append(NilaiAlat(x * p, f"search_news #{nomor[nama]} artikel {i} {bidang}: "
                                                      f"{angka.teks}", kelompok, posisi))
    return hasil


def _turunan(nilai: list[NilaiAlat]) -> list[tuple[float, str]]:
    per_kelompok: dict[int, list[NilaiAlat]] = {}
    for v in nilai:
        per_kelompok.setdefault(v.kelompok, []).append(v)
    hasil = []
    for isi in per_kelompok.values():
        for a in isi:
            for b in isi:
                if a.posisi == b.posisi:
                    continue
                operasi = [("|a - b|", abs(a.nilai - b.nilai))]
                if b.nilai != 0:
                    operasi += [("a / b", abs(a.nilai / b.nilai)),
                                ("|a - b| / b x 100", abs(a.nilai - b.nilai) / abs(b.nilai) * 100),
                                ("a / b x 100", abs(a.nilai / b.nilai) * 100)]
                for nama, h in operasi:
                    if math.isfinite(h):
                        hasil.append((h, f"{nama} dengan a = {a.label}; b = {b.label}"))
    hasil.sort(key=lambda x: x[0])
    return hasil


def _cari(urut: list[tuple[float, str]], kunci: list[float], tafsiran) -> str | None:
    for x, d, p in tafsiran:
        target = x * p
        batas = 0.5 * 10 ** (-d) * p + EPS_RELATIF * max(1.0, target)
        i = bisect.bisect_left(kunci, target - batas)
        if i < len(urut) and urut[i][0] <= target + batas:
            return urut[i][1]
    return None


def _format_tafsiran(tafsiran) -> str:
    bagian = []
    for x, d, p in tafsiran:
        teks = f"{x:.{d}f}".replace(".", ",") if d else _teks_nilai(x)
        if p != 1.0:
            teks += f" x {_teks_nilai(p)}"
        if teks not in bagian:
            bagian.append(teks)
    return " | ".join(bagian) if bagian else "(tidak terbaca)"


def periksa_narasi(narasi: str, keluaran_alat) -> list[Klaim]:
    """Status setiap klaim numerik di satu narasi terhadap keluaran alat run itu sendiri."""
    narasi = narasi or ""
    nilai = kumpulan_nilai(keluaran_alat)
    langsung = sorted(((abs(v.nilai), v.label) for v in nilai), key=lambda x: x[0])
    kunci_langsung = [x[0] for x in langsung]
    turunan = kunci_turunan = None
    hasil = []
    for urutan, angka in enumerate(angka_klaim(narasi), 1):
        sumber = _cari(langsung, kunci_langsung, angka.tafsiran)
        status = STATUS_LANGSUNG if sumber else None
        if status is None:
            if turunan is None:  # dihitung sekali per narasi, hanya bila dibutuhkan
                turunan = _turunan(nilai)
                kunci_turunan = [x[0] for x in turunan]
            sumber = _cari(turunan, kunci_turunan, angka.tafsiran)
            status = STATUS_TURUNAN if sumber else STATUS_TIDAK
        konteks = narasi[max(0, angka.mulai - 40):angka.akhir + 40].replace("\n", " ")
        hasil.append(Klaim(urutan=urutan, teks=angka.teks, tafsiran=_format_tafsiran(angka.tafsiran),
                           status=status, sumber=sumber or "", konteks=konteks))
    return hasil


# --- pelaporan (bagian 2.5) ---------------------------------------------------------------

def ringkas(per_narasi: list[tuple[str, list[Klaim]]], model: tuple[str, ...]) -> dict:
    """Ringkasan per model dari [(model, klaim satu narasi), ...]."""
    hasil = {}
    for m in model:
        daftar = [k for mm, ks in per_narasi if mm == m for k in ks]
        jumlah = Counter(k.status for k in daftar)
        n = len(daftar)
        cocok = jumlah[STATUS_LANGSUNG] + jumlah[STATUS_TURUNAN]
        tidak = Counter(k.teks for k in daftar if k.status == STATUS_TIDAK)
        hasil[m] = {
            "n_narasi": sum(1 for mm, _ in per_narasi if mm == m),
            "n_narasi_tanpa_klaim": sum(1 for mm, ks in per_narasi if mm == m and not ks),
            "n_klaim": n,
            "cocok_langsung": jumlah[STATUS_LANGSUNG],
            "turunan_sederhana": jumlah[STATUS_TURUNAN],
            "tidak_ditemukan": jumlah[STATUS_TIDAK],
            "proporsi_cocok": cocok / n if n else None,
            "proporsi_langsung": jumlah[STATUS_LANGSUNG] / n if n else None,
            "tersering_tidak_ditemukan": [{"angka": a, "jumlah": j}
                                          for a, j in sorted(tidak.items(), key=lambda x: (-x[1], x[0]))
                                          [:TERSERING]],
        }
    return hasil
