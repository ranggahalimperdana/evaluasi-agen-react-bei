"""Menjalankan semua skrip evaluasi v1 secara berurutan dan menyimpan output-nya ke ../hasil/log.

Log inilah bukti bahwa skrip benar-benar dijalankan: log skrip 01-08 memuat waktu jalan, commit
repo utama, hash data input, dan hash file rumus, lalu seluruh output skrip.

Cara pakai (butuh salinan repo utama yang privat):
    REPO_UTAMA=/jalur/ke/idx-stock-ai-agent-research python -B jalankan_semua.py
"""

import datetime as dt
import hashlib
import os
import subprocess
import sys
from pathlib import Path

SKRIP = Path(__file__).resolve().parent
LOG = SKRIP.parent / "hasil" / "log"
LOG.mkdir(parents=True, exist_ok=True)
URUTAN = sorted(p for p in SKRIP.glob("[0-9][0-9]_*.py"))
WIB = dt.timezone(dt.timedelta(hours=7))

ringkas = [f"Ringkasan jalan: {dt.datetime.now(WIB):%Y-%m-%d %H:%M:%S} WIB", ""]
env = {**os.environ, "PYTHONDONTWRITEBYTECODE": "1", "PYTHONIOENCODING": "utf-8"}
for p in URUTAN:
    hasil = subprocess.run([sys.executable, "-B", str(p)], cwd=SKRIP, capture_output=True, text=True,
                           encoding="utf-8", env=env)
    teks = hasil.stdout + (f"\n[stderr]\n{hasil.stderr}" if hasil.stderr.strip() else "")
    jalur = LOG / f"{p.stem}.txt"
    jalur.write_text(teks, encoding="utf-8")
    nilai_hash = hashlib.sha256(teks.encode("utf-8")).hexdigest()
    status = "berhasil" if hasil.returncode == 0 else f"GAGAL (kode {hasil.returncode})"
    ringkas.append(f"{p.name:28} {status:10} log {jalur.name} sha256 {nilai_hash}")
    print(f"{p.name:28} {status}")
    if hasil.returncode != 0:
        print(teks[-2000:])
        break
(LOG / "00_ringkasan_jalan.txt").write_text("\n".join(ringkas) + "\n", encoding="utf-8")
