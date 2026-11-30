"""evaluasi/inti.py — modul inti: kunci jawaban dan skor.

Modul ini tidak tahu asal datanya. Ia menerima deret harga (tanggal -> harga
penutupan tersesuaikan) dan daftar pasangan (kunci, keputusan). Tahap 1 (data
lama) dan tahap 2 (data resmi) memakainya apa adanya; yang berbeda hanya pemuat
data dan aturan pembersihannya.

KUNCI JAWABAN (preregistration/labeling_rule.md, evaluasi/aturan_tahap1.md bagian 4)
    perubahan = (Close(T+h) - Close(T)) / Close(T) x 100, dibulatkan 4 desimal,
    lalu > +2 BUY, < -2 SELL, selain itu HOLD (batas inklusif pada HOLD).
T+h adalah hari bursa ke-h setelah T. Tanpa `hari_resmi`, hari bursa = tanggal yang
ada di deret harga (aturan asli bagian 4). Dengan `hari_resmi` (aturan_tahap1.md
Amandemen 1), hari bursa = daftar hari bursa resmi yang diberikan pemanggil; deret
harga harus sudah bebas bar non-bursa, dan pemanggil memastikan kalender mencakup
semua tanggal yang dibutuhkan. Tanggal yang bukan hari bursa tidak dicarikan
pengganti, hari bursa resmi tanpa harga tidak ditambal, dan T+h yang belum ada
berstatus "menunggu".

SKOR (aturan_tahap1.md bagian 5)
    akurasi, precision/recall/F1 per kelas (0/0 = 0), Macro-F1 atas tiga kelas,
    matriks kebingungan (baris = kunci, kolom = keputusan), sebaran.
Jawaban tidak valid bisa dihitung sebagai keputusan TIDAK_VALID yang tidak pernah
sama dengan kunci (tidak_valid_salah=True), untuk tahap 2 bila diputuskan begitu.
Di tahap 1 kemampuan itu tidak dipakai.

Rumusnya ditulis di sini, tidak dipinjam dari evaluation/ maupun preregistration/
(arsip). Kesamaannya dengan kode lama dikunci tests/test_evaluasi_inti.py.
"""

import bisect
import math
from statistics import median

KELAS = ("BUY", "HOLD", "SELL")
TIDAK_VALID = "TIDAK VALID"
AMBANG_BELI = 2.0
AMBANG_JUAL = -2.0
DESIMAL = 4
HORIZON = (1, 2, 3, 4, 5)
HORIZON_UTAMA = 5

STATUS_ADA = "ada"
STATUS_MENUNGGU = "menunggu"
STATUS_BUKAN_HARI_BURSA = "bukan hari bursa"
STATUS_TANPA_HARGA = "hari bursa tanpa harga"  # Amandemen 1, A1.2 butir 5


class HargaRusak(ValueError):
    """Harga NaN, kosong, atau <= 0. Berkas harga harus dibekukan ulang, tidak ditambal."""


class HargaKurang(ValueError):
    """Deret harga tidak mencakup tanggal yang dibutuhkan (mis. T-5 untuk momentum)."""


# --- kunci jawaban ---------------------------------------------------------------

def klasifikasi(persen: float) -> str:
    """BUY bila > +2, SELL bila < -2, selain itu HOLD (labeling_rule.md pasal 3)."""
    if persen > AMBANG_BELI:
        return "BUY"
    if persen < AMBANG_JUAL:
        return "SELL"
    return "HOLD"


def perubahan_persen(awal: float, akhir: float) -> float:
    """(akhir - awal) / awal x 100, dibulatkan 4 desimal SEBELUM diklasifikasi."""
    return round((akhir - awal) / awal * 100, DESIMAL)


def harga_sah(harga: dict, tanggal: str) -> float:
    nilai = harga.get(tanggal)
    if (isinstance(nilai, bool) or not isinstance(nilai, (int, float))
            or not math.isfinite(nilai) or nilai <= 0):
        raise HargaRusak(f"harga {tanggal} tidak sah: {nilai!r}")
    return float(nilai)


def kalender(harga: dict) -> list[str]:
    """Hari bursa = tanggal yang ada di deret harga, terurut (ISO terurut = kronologis)."""
    return sorted(harga)


def geser(harga: dict, tanggal: str, n: int) -> str | None:
    """Hari bursa ke-n sesudah (n > 0) atau sebelum (n < 0) tanggal; None bila di luar deret.

    Tanggal sendiri harus hari bursa; pemanggil memeriksanya lebih dulu.
    """
    hari = kalender(harga)
    i = bisect.bisect_left(hari, tanggal)
    if i >= len(hari) or hari[i] != tanggal:
        raise ValueError(f"{tanggal} bukan hari bursa pada deret ini")
    j = i + n
    return hari[j] if 0 <= j < len(hari) else None


def geser_kalender(hari: tuple | list, tanggal: str, n: int) -> str | None:
    """Hari bursa resmi ke-n sesudah/sebelum tanggal; None bila di luar daftar.

    `hari` = daftar hari bursa resmi terurut; tanggal harus salah satunya.
    """
    i = bisect.bisect_left(hari, tanggal)
    if i >= len(hari) or hari[i] != tanggal:
        raise ValueError(f"{tanggal} bukan hari bursa resmi")
    j = i + n
    return hari[j] if 0 <= j < len(hari) else None


def _ada_di(hari, tanggal: str) -> bool:
    i = bisect.bisect_left(hari, tanggal)
    return i < len(hari) and hari[i] == tanggal


def kunci_jawaban(harga: dict, tanggal: str, h: int, hari_resmi: tuple | list | None = None) -> dict:
    """Kunci T+h untuk satu tanggal.

    {"status": "ada" | "menunggu" | "bukan hari bursa" | "hari bursa tanpa harga",
    "h": h}; bila "ada" juga tanggal_h, harga_T, harga_h, perubahan_persen, dan
    kunci. Tanpa `hari_resmi`, hari bursa = tanggal di deret harga (aturan asli).
    Dengan `hari_resmi` (daftar hari bursa resmi terurut, Amandemen 1) bisa muncul
    status "hari bursa tanpa harga".
    """
    if hari_resmi is None:
        if tanggal not in harga:
            return {"status": STATUS_BUKAN_HARI_BURSA, "h": h}
        tanggal_h = geser(harga, tanggal, h)
    else:
        if not _ada_di(hari_resmi, tanggal):
            return {"status": STATUS_BUKAN_HARI_BURSA, "h": h}
        tanggal_h = geser_kalender(hari_resmi, tanggal, h)
        if tanggal_h is not None and (not harga or tanggal_h > max(harga)):
            tanggal_h = None  # sesudah tanggal terakhir berkas harga: belum ada
    if tanggal_h is None:
        return {"status": STATUS_MENUNGGU, "h": h}
    if tanggal not in harga or tanggal_h not in harga:
        return {"status": STATUS_TANPA_HARGA, "h": h, "tanggal_h": tanggal_h,
                "tidak_ada": [t for t in (tanggal, tanggal_h) if t not in harga]}
    harga_t, harga_h = harga_sah(harga, tanggal), harga_sah(harga, tanggal_h)
    persen = perubahan_persen(harga_t, harga_h)
    return {"status": STATUS_ADA, "h": h, "tanggal_h": tanggal_h, "harga_T": harga_t,
            "harga_h": harga_h, "perubahan_persen": persen, "kunci": klasifikasi(persen)}


def status_pasangan(harga: dict, tanggal: str, hari_resmi: tuple | list,
                    horizon: tuple = HORIZON, mundur: int | None = 5) -> dict:
    """Status kunci satu pasangan menurut kalender resmi (Amandemen 1, A1.2-A1.3).

    Urutan: "bukan hari bursa" (T bukan hari bursa resmi), lalu "hari bursa tanpa
    harga" (T, T+1..T+h, atau T-`mundur` adalah hari bursa resmi yang tidak lebih
    akhir dari tanggal terakhir deret, tetapi harganya tidak ada), lalu "menunggu"
    (T+h terbesar sesudah tanggal terakhir deret), selain itu "ada".
    HargaKurang bila T-`mundur` lebih awal dari tanggal pertama deret atau di luar
    kalender: berkas atau kalendernya kurang panjang.
    """
    if not _ada_di(hari_resmi, tanggal):
        return {"status": STATUS_BUKAN_HARI_BURSA}
    ujung = max(harga) if harga else ""
    dibutuhkan = [tanggal]
    for h in horizon:
        t = geser_kalender(hari_resmi, tanggal, h)
        if t is not None and t <= ujung:
            dibutuhkan.append(t)
    if mundur:
        awal = geser_kalender(hari_resmi, tanggal, -mundur)
        if awal is None:
            raise HargaKurang(f"kalender tidak mencakup {mundur} hari bursa sebelum {tanggal}")
        if not harga or awal < min(harga):
            raise HargaKurang(f"berkas harga tidak mencapai {mundur} hari bursa sebelum {tanggal}; "
                              f"bekukan ulang dengan rentang yang lebih panjang")
        dibutuhkan.append(awal)
    tidak_ada = sorted(t for t in set(dibutuhkan) if t <= ujung and t not in harga)
    if tidak_ada:
        return {"status": STATUS_TANPA_HARGA, "tidak_ada": tidak_ada}
    terjauh = geser_kalender(hari_resmi, tanggal, max(horizon))
    if terjauh is None or terjauh > ujung:
        return {"status": STATUS_MENUNGGU}
    return {"status": STATUS_ADA}


def tanggal_kunci_terakhir(harga: dict, h: int = HORIZON_UTAMA,
                           hari_resmi: tuple | list | None = None) -> str | None:
    """Tanggal data paling akhir yang kunci T+h-nya sudah bisa dihitung dari deret ini."""
    if hari_resmi is None:
        hari = kalender(harga)
        return hari[-1 - h] if len(hari) > h else None
    if not harga:
        return None
    i = bisect.bisect_right(hari_resmi, max(harga)) - 1  # hari bursa resmi terakhir yang berharga
    return hari_resmi[i - h] if i - h >= 0 else None


# --- skor ---------------------------------------------------------------------------

def skor(baris: list[tuple[str, str]], *, tidak_valid_salah: bool = False) -> dict:
    """Skor dari daftar (kunci, keputusan).

    Tanpa tidak_valid_salah, keputusan wajib salah satu dari KELAS. Dengan
    tidak_valid_salah, keputusan TIDAK_VALID boleh ada: dihitung salah, tidak
    menambah jumlah keputusan kelas mana pun, tetapi tetap menambah jumlah kunci
    kelasnya (jadi menurunkan recall). Bila daftar kosong, akurasi dan Macro-F1
    bernilai None.
    """
    kolom = KELAS + ((TIDAK_VALID,) if tidak_valid_salah else ())
    for kunci, keputusan in baris:
        if kunci not in KELAS:
            raise ValueError(f"kunci {kunci!r} bukan BUY/HOLD/SELL")
        if keputusan not in kolom:
            raise ValueError(f"keputusan {keputusan!r} tidak dikenal"
                             + ("" if tidak_valid_salah else
                                " (jawaban tidak valid hanya boleh dengan tidak_valid_salah=True)"))
    n = len(baris)
    benar = sum(1 for kunci, keputusan in baris if kunci == keputusan)
    per_kelas = {}
    for kelas in KELAS:
        tp = sum(1 for kunci, keputusan in baris if kunci == kelas and keputusan == kelas)
        diputuskan = sum(1 for _, keputusan in baris if keputusan == kelas)
        dukungan = sum(1 for kunci, _ in baris if kunci == kelas)
        precision = tp / diputuskan if diputuskan else 0.0
        recall = tp / dukungan if dukungan else 0.0
        f1 = 2 * precision * recall / (precision + recall) if precision + recall else 0.0
        per_kelas[kelas] = {"benar": tp, "diputuskan": diputuskan, "kunci": dukungan,
                            "precision": precision, "recall": recall, "f1": f1}
    return {
        "n": n,
        "benar": benar,
        "akurasi": benar / n if n else None,
        "macro_f1": sum(per_kelas[k]["f1"] for k in KELAS) / len(KELAS) if n else None,
        "per_kelas": per_kelas,
        "matriks": {k: {p: sum(1 for kk, pp in baris if kk == k and pp == p) for p in kolom}
                    for k in KELAS},
        "sebaran_keputusan": {p: sum(1 for _, pp in baris if pp == p) for p in kolom},
        "sebaran_kunci": {k: sum(1 for kk, _ in baris if kk == k) for k in KELAS},
        "tidak_valid_salah": tidak_valid_salah,
    }


def kelas_mayoritas(sebaran_kunci: dict) -> dict:
    """Kelas terbanyak di kunci jawaban dan proporsinya (labeling_rule.md pasal 8)."""
    total = sum(sebaran_kunci.values())
    if not total:
        return {"kelas": [], "proporsi": None}
    terbanyak = max(sebaran_kunci.values())
    return {"kelas": [k for k in KELAS if sebaran_kunci.get(k) == terbanyak],
            "proporsi": terbanyak / total}


def kesepakatan(baris: list[tuple[str, str]]) -> dict:
    """(keputusan A, keputusan B) -> persen keputusan sama dan tabel silang 3x3 (baris A)."""
    n = len(baris)
    sama = sum(1 for a, b in baris if a == b)
    return {"n": n, "sama": sama, "persen_sama": sama / n * 100 if n else None,
            "tabel": {a: {b: sum(1 for x, y in baris if x == a and y == b) for b in KELAS}
                      for a in KELAS}}


def benar_salah_berpasangan(baris: list[tuple[str, str, str]]) -> dict:
    """(kunci, keputusan A, keputusan B) -> keduanya benar / hanya A / hanya B / keduanya salah."""
    hasil = {"n": len(baris), "keduanya_benar": 0, "hanya_a_benar": 0, "hanya_b_benar": 0,
             "keduanya_salah": 0}
    for kunci, a, b in baris:
        if a == kunci and b == kunci:
            hasil["keduanya_benar"] += 1
        elif a == kunci:
            hasil["hanya_a_benar"] += 1
        elif b == kunci:
            hasil["hanya_b_benar"] += 1
        else:
            hasil["keduanya_salah"] += 1
    return hasil


def ringkas_angka(nilai: list[float]) -> dict:
    """n, rata-rata, median, terkecil, terbesar, dan sebaran nilai (untuk perilaku alat)."""
    if not nilai:
        return {"n": 0, "rata_rata": None, "median": None, "terkecil": None, "terbesar": None,
                "sebaran": {}}
    sebaran: dict[str, int] = {}
    for v in sorted(nilai):
        sebaran[str(v)] = sebaran.get(str(v), 0) + 1
    return {"n": len(nilai), "rata_rata": sum(nilai) / len(nilai), "median": median(nilai),
            "terkecil": min(nilai), "terbesar": max(nilai), "sebaran": sebaran}
