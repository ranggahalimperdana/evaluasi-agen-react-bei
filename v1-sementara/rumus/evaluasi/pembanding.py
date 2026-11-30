"""evaluasi/pembanding.py — pembanding naif (aturan_tahap1.md bagian 6).

Semua pembanding dinilai pada pasangan yang sama dengan model:

  * Aturan RSI (aturan yang sudah ada, evaluation/compute_baselines.py):
    RSI-14 < 30 -> BUY, > 70 -> SELL, selain itu HOLD (batas eksklusif).
  * Selalu BUY dan selalu HOLD.
  * Momentum 5 hari (definisi pra-proposal):
    m = (Close(T) - Close(T-5)) / Close(T-5) x 100, dibulatkan 4 desimal, lalu
    ambang yang sama dengan kunci jawaban (> +2 BUY, < -2 SELL, selain itu HOLD).
    T-5 = hari bursa ke-5 sebelum T; hanya memakai harga sampai T.
"""

from evaluasi import inti

RSI_BAWAH = 30.0  # = RSI_OVERSOLD di evaluation/compute_baselines.py
RSI_ATAS = 70.0   # = RSI_OVERBOUGHT di evaluation/compute_baselines.py
MOMENTUM_HARI = 5

NAMA = ("rsi", "selalu_buy", "selalu_hold", "momentum")
LABEL = {"rsi": "Aturan RSI", "selalu_buy": "Selalu BUY", "selalu_hold": "Selalu HOLD",
         "momentum": "Momentum 5 hari"}


def aturan_rsi(rsi: float) -> str:
    if rsi < RSI_BAWAH:
        return "BUY"
    if rsi > RSI_ATAS:
        return "SELL"
    return "HOLD"


def momentum(harga: dict, tanggal: str, hari: int = MOMENTUM_HARI,
             hari_resmi: tuple | list | None = None) -> dict:
    """{"tanggal_awal", "harga_awal", "harga_T", "persen", "keputusan"}.

    HargaKurang bila T bukan hari bursa atau deret harga tidak mencapai T-5. Dengan
    `hari_resmi` (aturan_tahap1.md Amandemen 1, A1.3), T-5 dihitung pada kalender
    resmi, dan harga T atau T-5 yang tidak ada juga HargaKurang (pemanggil sudah
    menyaring pasangan seperti itu lewat inti.status_pasangan).
    """
    if hari_resmi is None:
        if tanggal not in harga:
            raise inti.HargaKurang(f"{tanggal} bukan hari bursa pada berkas harga")
        awal = inti.geser(harga, tanggal, -hari)
    else:
        if tanggal not in hari_resmi:
            raise inti.HargaKurang(f"{tanggal} bukan hari bursa resmi")
        awal = inti.geser_kalender(hari_resmi, tanggal, -hari)
        if awal is not None and (not harga or awal < min(harga)):
            awal = None
        elif awal is not None and (awal not in harga or tanggal not in harga):
            raise inti.HargaKurang(f"harga {tanggal} atau {awal} tidak ada di berkas harga")
    if awal is None:
        raise inti.HargaKurang(
            f"berkas harga tidak mencapai {hari} hari bursa sebelum {tanggal}; bekukan ulang "
            f"dengan rentang yang lebih panjang")
    harga_awal, harga_t = inti.harga_sah(harga, awal), inti.harga_sah(harga, tanggal)
    persen = inti.perubahan_persen(harga_awal, harga_t)
    return {"tanggal_awal": awal, "harga_awal": harga_awal, "harga_T": harga_t,
            "persen": persen, "keputusan": inti.klasifikasi(persen)}
