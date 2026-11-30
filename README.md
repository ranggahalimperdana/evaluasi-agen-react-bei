# Evaluasi Agen ReAct Claude vs DeepSeek pada Sinyal Saham Perbankan BEI

**Versi 1 (sementara)** · dihitung 30 November 2026 · data resmi 26 Oktober s.d. 27 November 2026

Repositori ini memuat evaluasi sementara dari penelitian skripsi yang membandingkan dua agen
*Reasoning-Acting* (ReAct) berbasis Claude dan DeepSeek dalam mengklasifikasikan sinyal BUY/HOLD/SELL
untuk empat saham perbankan di Bursa Efek Indonesia. Semua hasil bisa dibaca langsung di halaman ini
tanpa menjalankan program. Bukti bahwa perhitungannya benar-benar dijalankan ada di folder log.

| Keterangan | Isi |
|---|---|
| Versi | v1 sementara (30 November 2026). Versi v2 final menyusul setelah label T+5 hari terakhir lengkap (11 Desember 2026). |
| Data run | 26 Okt – 27 Nov 2026: 24 hari bursa, 96 kasus per model per kondisi. Tanggal 6 Nov tidak terekam dan tidak diganti. |
| Data berlabel | 26 Okt – 20 Nov 2026: 19 hari bursa, 76 kasus per model per kondisi (label T+5 sudah lengkap). |
| Model | Claude Sonnet 5 dan DeepSeek V4-Pro, melalui OpenRouter |
| Emiten | BBCA, BBRI, BMRI, BBNI |
| Kondisi | A = agen dengan berita (utama), B = agen tanpa berita, C = alur tetap nonagentik |
| Label | Return harga tutup T ke T+5: BUY bila > +2%, SELL bila < −2%, selain itu HOLD |
| Sumber data | Repo penelitian utama (privat), commit `c121924`, hanya dibaca |

> **Penting dibaca lebih dulu**
>
> 1. Ini **hasil sementara dan deskriptif**. Uji McNemar, koreksi Holm, dan interval kepercayaan belum dihitung.
>    Hasil resmi dihitung di repo utama sesuai praregistrasi (26 Oktober 2026, beserta Amandemen 1),
>    setelah harga dibekukan sesudah 11 Desember 2026.
> 2. Hasil sementara ini dilihat pada **30 November 2026**, sebelum pengumpulan data selesai dan sebelum
>    skrip evaluasi resmi Tahap 2 ditulis. Rencana analisis tidak diubah karena hasil ini.
> 3. Harga berasal dari snapshot 27 November 2026, belum harga yang dibekukan.
> 4. Simulasi paper trading berada **di luar rancangan penelitian** dan **bukan saran investasi**.

## Daftar isi

1. [Ringkasan temuan sementara](#1-ringkasan-temuan-sementara)
2. [Peta evaluasi RQ1–RQ4](#2-peta-evaluasi-rq1rq4)
3. [Status evaluasi](#3-status-evaluasi)
4. [RQ1 dan RQ2: kinerja klasifikasi](#4-rq1-dan-rq2-kinerja-klasifikasi)
5. [RQ3: perilaku tools dan alur tetap](#5-rq3-perilaku-tools-dan-alur-tetap)
6. [RQ4: keterlacakan angka](#6-rq4-keterlacakan-angka)
7. [Analisis pendukung](#7-analisis-pendukung)
8. [Simulasi paper trading Rp1 juta](#8-simulasi-paper-trading-rp1-juta)
9. [Bukti perhitungan](#9-bukti-perhitungan)
10. [Struktur repositori, versi, dan lisensi](#10-struktur-repositori-versi-dan-lisensi)

## 1. Ringkasan temuan sementara

1. **Kinerja Claude dan DeepSeek hampir sama.** Macro-F1 kondisi A: Claude 0,203 dan DeepSeek 0,199.
   Kasus yang hanya benar di Claude ada 8, yang hanya benar di DeepSeek ada 7.
2. **Agen belum mengungguli aturan sederhana.** Pada Macro-F1, kedua agen berada di atas RSI dan
   selalu HOLD, tetapi di bawah momentum 5 hari dan selalu BUY. Pada akurasi, kedua agen berada di bawah
   keempat baseline. Perbandingan dengan baseline bersifat deskriptif.
3. **Perilakunya berbeda.** DeepSeek memanggil alat lebih banyak (3,5 vs 2,1 per run), memakai 2,2 kali
   token, dan lebih sering berubah keputusan saat dijalankan ulang (konsisten 65–75% vs 85–90%).
4. **Angka dalam narasi agen terlacak ke data.** Sebanyak 98% angka di narasi cocok dengan keluaran tools
   yang diterima agen.
5. **Simulasi paper trading Rp1 juta** (di luar rancangan): DeepSeek +10,6%, beli & tahan +9,0%, Claude +7,8%.
   Hasil ini sangat bergantung pada aturan simulasi dan pada fase pasar yang sedang naik.

## 2. Peta evaluasi RQ1–RQ4

```text
RENCANA EVALUASI DATA RESMI (26 Okt–4 Des) · kunci: label T+5, ambang ±2%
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
│   └── Catatan    B kehilangan berita sekaligus satu pilihan alat
│
├── RQ3 · Perilaku tools + agen vs alur tetap                      [EKSPLORATIF]
│   ├── Perilaku   jumlah, urutan, kata kunci, titik berhenti
│   │              pemanggilan tools (dari jejak run agen)
│   ├── Agen vs C  kesamaan keputusan + selisih kinerja + IK 95%
│   ├── Uji        tidak ada, deskriptif
│   └── Catatan    dibaca sebagai beda dua cara kerja (pilih info
│                  sendiri vs dipilihkan), bukan efek otonomi murni
│
├── RQ4 · Keterlacakan justifikasi                                 [EKSPLORATIF]
│   ├── Data       narasi kondisi A, 2 model, maks 240
│   ├── Kode       proporsi angka di narasi yang cocok dengan keluaran tools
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

IK = interval kepercayaan. u1 = run pertama, u2 = run ulang dengan data hari yang sama.

## 3. Status evaluasi

| No | Bagian | Komponen evaluasi | Sifat | Status | Cakupan data | Hasil sementara |
|---|---|---|---|---|---|---|
| 1 | RQ1 | Akurasi, Macro-F1, recall per kelas, confusion matrix | Analisis utama | Selesai (sementara) | s.d. 20 Nov (76 kasus) | Macro-F1: Claude 0,203; DeepSeek 0,199 |
| 2 | RQ1 | Perbandingan dengan empat baseline | Analisis utama | Selesai (sementara) | s.d. 20 Nov (76 kasus) | Macro-F1 momentum 0,233; selalu BUY 0,222; selalu HOLD 0,170; RSI 0,169 |
| 3 | RQ1 | Uji H1: McNemar eksak dan koreksi Holm | Konfirmatori | Belum | – | Menunggu data lengkap dan skrip resmi |
| 4 | RQ1 | Besar selisih Claude–DeepSeek dan IK 95% | Analisis utama | Sebagian | s.d. 20 Nov (76 kasus) | Selisih Macro-F1 +0,004; IK belum dihitung |
| 5 | RQ2 | Selisih kinerja kondisi A dan B per model | Analisis utama | Selesai (sementara) | s.d. 20 Nov (76 kasus) | Akurasi Claude +0,039, DeepSeek +0,066 |
| 6 | RQ2 | Uji H2 dan H3: McNemar eksak dan koreksi Holm | Konfirmatori | Belum | – | Menunggu data lengkap dan skrip resmi |
| 7 | RQ2 | IK 95% selisih kondisi A dan B | Analisis utama | Belum | – | Menunggu data lengkap dan skrip resmi |
| 8 | RQ3 | Pola pemanggilan tools | Eksploratif | Selesai (sementara) | s.d. 27 Nov (96 kasus) | Panggilan per run kondisi A: Claude 2,1; DeepSeek 3,5 |
| 9 | RQ3 | Kesamaan keputusan agen (A) dan alur tetap (C) | Eksploratif | Selesai (sementara) | s.d. 27 Nov (96 kasus) | Claude 78,1%; DeepSeek 61,5% |
| 10 | RQ3 | Selisih kinerja agen (A) dan alur tetap (C) dengan IK 95% | Eksploratif | Sebagian | s.d. 20 Nov (76 kasus) | Selisih Macro-F1: Claude +0,037; DeepSeek −0,051; IK belum |
| 11 | RQ4 | Konsistensi bukti numerik (klaim numerik) | Eksploratif | Selesai (sementara) | s.d. 27 Nov (189 narasi) | Cocok: Claude 98,3%; DeepSeek 98,1% |
| 12 | RQ4 | Skor relevansi dan koherensi oleh juri LLM | Eksploratif | Belum | – | Menunggu data lengkap; memerlukan API juri |
| 13 | RQ4 | Validasi juri: 25 narasi, Cohen's kappa ≥ 0,61 dan IK 95% | Eksploratif | Belum | – | Sampel diundi dari seluruh data resmi |
| 14 | Pendukung | Profil horizon T+1 s.d. T+4 | Eksploratif | Selesai (sementara) | s.d. 20 Nov (76 kasus) | Macro-F1 kondisi A terendah pada T+5 |
| 15 | Pendukung | Uji kepekaan ambang 1%; 1,5%; 2,5%; 3% | Eksploratif | Sebagian | s.d. 20 Nov (76 kasus) | Selisih Claude–DeepSeek ≤ 0,02; momentum belum |
| 16 | Pendukung | Konsistensi u1 dan u2 | Eksploratif | Sebagian | 5 dari 6 hari undian | Claude 85–90%; DeepSeek 65–75% |
| 17 | Pendukung | Audit penyedia OpenRouter | Eksploratif | Belum | – | Memerlukan kunci API OpenRouter |
| 18 | Pendukung | Kasus hilang dan jawaban tidak valid | Kontrol kualitas data | Selesai (sementara) | s.d. 27 Nov (96 kasus) | 6 Nov tidak terekam; 11 jawaban tidak valid dari 576 run |
| 19 | Pendukung | Penandaan ex-dividen dan pemecahan saham | Kontrol kualitas data | Sebagian | Deret harga s.d. 27 Nov | Tidak ditemukan; belum dicocokkan dengan keterbukaan informasi BEI |
| 20 | Tambahan | Biaya pemanggilan model (jumlah token) | Tambahan, tidak dipraregistrasi | Sebagian | s.d. 27 Nov (96 kasus) | Token per kasus kondisi A: Claude 6.664; DeepSeek 14.762 |

## 4. RQ1 dan RQ2: kinerja klasifikasi

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="v1-sementara/hasil/grafik/macro_f1_t5_gelap.svg">
  <img alt="Grafik batang Macro-F1 horizon T+5: momentum 0,233; selalu BUY 0,222; Claude A 0,203; DeepSeek A 0,199; selalu HOLD 0,170; RSI 0,169" src="v1-sementara/hasil/grafik/macro_f1_t5_terang.svg" width="100%">
</picture>

Sebaran kunci jawaban T+5 pada 76 kasus: **BUY 38, HOLD 26, SELL 12**. Separuh kasus naik lebih dari 2%,
sehingga tebakan "selalu BUY" ikut diuntungkan.

| Pelaku | Akurasi | Macro-F1 | Recall BUY | Recall HOLD | Recall SELL | Jawaban tidak valid |
|---|---:|---:|---:|---:|---:|---:|
| Claude A (agen + berita) | 0,276 | 0,203 | 0,39 | 0,23 | 0,00 | 1 |
| DeepSeek A (agen + berita) | 0,263 | 0,199 | 0,32 | 0,31 | 0,00 | 2 |
| Claude B (agen tanpa berita) | 0,237 | 0,207 | 0,18 | 0,38 | 0,08 | 0 |
| DeepSeek B (agen tanpa berita) | 0,197 | 0,194 | 0,16 | 0,27 | 0,17 | 5 |
| Claude C (alur tetap) | 0,224 | 0,166 | 0,26 | 0,27 | 0,00 | 1 |
| DeepSeek C (alur tetap) | 0,276 | 0,250 | 0,37 | 0,19 | 0,17 | 0 |
| RSI | 0,303 | 0,169 | 0,03 | 0,85 | 0,00 | – |
| Momentum 5 hari | 0,289 | 0,233 | 0,45 | 0,12 | 0,17 | – |
| Selalu BUY | 0,500 | 0,222 | 1,00 | 0,00 | 0,00 | – |
| Selalu HOLD | 0,342 | 0,170 | 0,00 | 1,00 | 0,00 | – |

Jawaban tidak valid dihitung sebagai keputusan salah, tidak dibuang, dan tidak diubah menjadi HOLD.

**Perbandingan berpasangan** (deskriptif; selisih = kiri − kanan):

| Kode | Perbandingan | Selisih akurasi | Selisih Macro-F1 | Hanya kiri benar | Hanya kanan benar | Keputusan sama |
|---|---|---:|---:|---:|---:|---:|
| H1 | Claude A vs DeepSeek A | +0,013 | +0,004 | 8 | 7 | 54 dari 76 |
| H2 | Claude A vs Claude B | +0,039 | −0,005 | 9 | 6 | 53 dari 76 |
| H3 | DeepSeek A vs DeepSeek B | +0,066 | +0,005 | 12 | 7 | 49 dari 76 |
| RQ3 | Claude A vs Claude C | +0,053 | +0,037 | 7 | 3 | 58 dari 76 |
| RQ3 | DeepSeek A vs DeepSeek C | −0,013 | −0,051 | 7 | 8 | 48 dari 76 |

<details>
<summary><b>Confusion matrix kondisi A</b> (baris = kunci jawaban, kolom = keputusan agen)</summary>

| Claude A | BUY | HOLD | SELL | Tidak valid |
|---|---:|---:|---:|---:|
| Kunci BUY (38) | 15 | 20 | 2 | 1 |
| Kunci HOLD (26) | 17 | 6 | 3 | 0 |
| Kunci SELL (12) | 3 | 9 | 0 | 0 |

| DeepSeek A | BUY | HOLD | SELL | Tidak valid |
|---|---:|---:|---:|---:|
| Kunci BUY (38) | 12 | 22 | 3 | 1 |
| Kunci HOLD (26) | 17 | 8 | 1 | 0 |
| Kunci SELL (12) | 0 | 11 | 0 | 1 |

Pola utama: saat kunci jawabannya BUY, kedua agen sering menjawab HOLD, dan tidak ada kasus SELL yang tertebak.

</details>

## 5. RQ3: perilaku tools dan alur tetap

Data: semua run resmi 26 Okt – 27 Nov (96 run per model per kondisi). Ronde = berapa kali agen berhenti
untuk memanggil alat sebelum menjawab.

| | Panggilan alat per run | get_stock_data per run | search_news per run | Ronde per run | Kueri berita unik | Pola paling sering |
|---|---:|---:|---:|---:|---:|---|
| Claude A | 2,12 | 1,00 | 1,12 | 1,08 | 16 | kedua alat sekaligus lalu menjawab (89 dari 96) |
| DeepSeek A | 3,47 | 1,07 | 2,40 | 2,26 | 127 | kedua alat, lalu mencari berita lagi (33 dari 96) |
| Claude B | 1,00 | 1,00 | – | 1,00 | – | satu kali get_stock_data (96 dari 96) |
| DeepSeek B | 1,91 | 1,91 | – | 1,91 | – | get_stock_data dua kali (44 dari 96) |

- Kueri berita Claude sebagian besar hanya kode saham ("BBCA", "BBRI", "BBNI"), rata-rata 1,6 kata.
  Kueri DeepSeek rata-rata 3,6 kata dan lebih beragam, misalnya "BBRI kinerja laba kredit".
- Pada kondisi tanpa berita, DeepSeek beberapa kali memanggil get_stock_data berulang. Tiga run mencapai
  batas langkah (8 kali panggil) dan berakhir sebagai jawaban tidak valid.
- **Kesamaan keputusan agen (A) dengan alur tetap (C):** Claude 75 dari 96 (78,1%), DeepSeek 59 dari 96 (61,5%).
  Angka ini sejalan dengan perilakunya: Claude bekerja hampir seperti alur tetap.

## 6. RQ4: keterlacakan angka

Setiap angka di narasi kondisi A dicocokkan dengan keluaran tools yang benar-benar diterima agen pada run itu.

| Model | Narasi | Klaim angka | Cocok langsung | Turunan sederhana | Tidak ditemukan | Proporsi cocok |
|---|---:|---:|---:|---:|---:|---:|
| Claude | 95 | 1.005 | 977 | 11 | 17 | 98,3% |
| DeepSeek | 94 | 1.122 | 1.068 | 33 | 21 | 98,1% |

Angka yang tidak ditemukan sebagian besar bukan karangan. Contohnya angka 70 sebagai batas jenuh beli RSI
(pengetahuan umum, bukan keluaran tools), serta level harga yang dipotong alih-alih dibulatkan
(4.491,86 ditulis 4491). "Cocok" juga tidak berarti penalarannya benar: penilaian relevansi dan koherensi
oleh juri LLM belum dikerjakan.

## 7. Analisis pendukung

### Profil horizon

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="v1-sementara/hasil/grafik/profil_horizon_gelap.svg">
  <img alt="Grafik garis Macro-F1 dari T+1 sampai T+5 untuk Claude A, DeepSeek A, dan momentum 5 hari" src="v1-sementara/hasil/grafik/profil_horizon_terang.svg" width="100%">
</picture>

| Horizon | Kunci BUY/HOLD/SELL | Claude A | DeepSeek A | Momentum 5 hari |
|---|---|---:|---:|---:|
| T+1 | 13 / 54 / 9 | 0,329 | 0,313 | 0,230 |
| T+2 | 26 / 35 / 15 | 0,377 | 0,282 | 0,366 |
| T+3 | 32 / 27 / 17 | 0,358 | 0,293 | 0,353 |
| T+4 | 34 / 27 / 15 | 0,285 | 0,250 | 0,283 |
| T+5 | 38 / 26 / 12 | 0,203 | 0,199 | 0,233 |

Horizon utama tetap T+5. Profil T+1 s.d. T+4 hanya eksploratif dan tidak dipakai untuk mengganti horizon utama.

### Uji kepekaan ambang (horizon T+5, Macro-F1)

| Ambang | Kunci BUY/HOLD/SELL | Claude A | DeepSeek A | RSI | Selalu BUY | Selalu HOLD |
|---|---|---:|---:|---:|---:|---:|
| ±1,0% | 43 / 18 / 15 | 0,192 | 0,195 | 0,143 | 0,241 | 0,128 |
| ±1,5% | 39 / 23 / 14 | 0,213 | 0,211 | 0,152 | 0,226 | 0,155 |
| ±2,0% | 38 / 26 / 12 | 0,203 | 0,199 | 0,169 | 0,222 | 0,170 |
| ±2,5% | 34 / 30 / 12 | 0,228 | 0,210 | 0,191 | 0,206 | 0,189 |
| ±3,0% | 33 / 32 / 11 | 0,247 | 0,228 | 0,202 | 0,202 | 0,198 |

Kesimpulan "Claude dan DeepSeek hampir sama" bertahan di semua ambang (selisih paling besar 0,02).
Posisi agen terhadap selalu BUY berbalik: kalah di ambang 1–2%, menang di ambang 2,5–3%.
Momentum tidak ikut karena aturan ambangnya pada uji kepekaan belum ditetapkan.

### Konsistensi u1 vs u2 (5 hari undian yang sudah lewat, 20 pasangan per baris)

| Model | Kondisi A | Kondisi B | Kondisi C |
|---|---:|---:|---:|
| Claude | 90% | 90% | 85% |
| DeepSeek | 65% | 75% | 70% |

Temperature diminta 0 untuk kedua model, tetapi keputusan DeepSeek lebih sering berubah saat dijalankan ulang.

### Jumlah token per kasus (analisis tambahan, tidak dipraregistrasi)

| Model | Kondisi A | Kondisi B | Kondisi C |
|---|---:|---:|---:|
| Claude | 6.664 | 3.831 | 2.578 |
| DeepSeek | 14.762 | 7.764 | 3.073 |

DeepSeek A memakai sekitar 2,2 kali token Claude A. Run yang pernah mencapai batas langkah: DeepSeek A 4 run,
DeepSeek B 6 run (token panggilan terakhirnya tidak tercatat).

## 8. Simulasi paper trading Rp1 juta

> Simulasi ini berada **di luar rancangan penelitian**. Penelitian tidak mengukur kinerja portofolio.
> Hasil di bawah hanya gambaran tambahan dan **bukan saran investasi**.

**Aturan simulasi**

- Modal Rp1.000.000 per strategi, dibagi rata ke empat bank (Rp250.000 per bank). Saham dianggap bisa dibeli pecahan.
- Sinyal hari T dibuat setelah pasar tutup, lalu dieksekusi di harga pembukaan hari bursa berikutnya.
- BUY = beli bila belum memegang. SELL = jual bila sedang memegang (tanpa *short selling*).
  HOLD, jawaban tidak valid, dan hari tanpa sinyal (6 Nov) = tidak ada tindakan.
- Biaya beli 0,15% dan jual 0,25%. Semua posisi dijual di harga tutup 27 November.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="v1-sementara/hasil/grafik/paper_trading_gelap.svg">
  <img alt="Grafik garis nilai portofolio harian lima strategi dari 26 Oktober sampai 27 November 2026" src="v1-sementara/hasil/grafik/paper_trading_terang.svg" width="100%">
</picture>

| Strategi | Nilai akhir | Return | Transaksi (beli + jual) | Waktu memegang saham |
|---|---:|---:|---:|---:|
| DeepSeek (agen + berita) | Rp1.105.943 | +10,59% | 12 | 56% |
| Beli & tahan (selalu BUY) | Rp1.090.110 | +9,01% | 8 | 100% |
| DeepSeek (alur tetap) | Rp1.080.327 | +8,03% | 16 | 74% |
| Claude (agen + berita) | Rp1.077.811 | +7,78% | 10 | 72% |
| Claude (alur tetap) | Rp1.072.166 | +7,22% | 8 | 66% |
| Momentum 5 hari | Rp1.068.183 | +6,82% | 16 | 71% |
| RSI | Rp1.031.009 | +3,10% | 2 | 16% |

**Ada fase rugi.** Nilai harian dihitung seolah semua saham dijual di harga tutup hari itu (sudah dipotong biaya jual):

| Strategi | Nilai terendah | Tanggal | Hari di bawah modal | Transaksi rugi |
|---|---:|---|---:|---|
| Claude (agen + berita) | Rp966.865 (−3,31%) | 4 Nov | 11 | 1 dari 5 (BMRI −4,51%) |
| DeepSeek (agen + berita) | Rp996.985 (−0,30%) | 27 Okt | 5 | 1 dari 6 (BBCA −1,21%) |
| Beli & tahan (selalu BUY) | Rp936.231 (−6,38%) | 3 Nov | 10 | 0 dari 4 |

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="v1-sementara/hasil/grafik/pergerakan_harga_gelap.svg">
  <img alt="Grafik garis perubahan harga tutup BBCA, BBRI, BMRI, dan BBNI dari 26 Oktober sampai 27 November 2026" src="v1-sementara/hasil/grafik/pergerakan_harga_terang.svg" width="100%">
</picture>

Keempat bank menyentuh titik terendah pada 3–4 November, lalu naik sampai 27 November. BBCA naik paling kuat
(+21,5% dari 26 Oktober), sedangkan tiga bank lain hanya +2,8% s.d. +6,5%. Karena itu, strategi yang ikut
memegang BBCA saat naik mendapat hasil tertinggi.

**Hasil sangat bergantung pada aturan.** Bila HOLD diartikan "jual dan keluar", hasilnya menjadi Claude +3,38%,
DeepSeek +5,41%, dan momentum +2,74%, semuanya di bawah beli & tahan (+9,01%).

<details>
<summary><b>Contoh hitungan manual</b>: DeepSeek (agen + berita), BBCA, modal Rp250.000</summary>

| Langkah | Hitungan | Faktor |
|---|---|---:|
| Sinyal BUY 26 Okt → beli 27 Okt di harga buka 4.940; sinyal SELL 29 Okt → jual 30 Okt di harga buka 4.900 | (4.900 × 0,9975) / (4.940 × 1,0015) | 0,9879 |
| Sinyal BUY 3 Nov → beli 4 Nov di harga buka 4.840; dipegang sampai harga tutup 27 Nov 6.000 | (6.000 × 0,9975) / (4.840 × 1,0015) | 1,2347 |
| Nilai akhir | Rp250.000 × 0,9879 × 1,2347 | Rp304.957 (+22,0%) |

Rumus umum: nilai akhir per bank = 250.000 × hasil kali [(harga jual × 0,9975) / (harga beli × 1,0015)]
untuk setiap transaksi. Semua transaksi ada di [`paper_trading_transaksi.csv`](v1-sementara/hasil/data/paper_trading_transaksi.csv).
Nilai akhir setiap strategi sudah dihitung dengan dua cara (simulasi harian dan daftar transaksi) dan hasilnya sama.

</details>

## 9. Bukti perhitungan

Semua angka di halaman ini berasal dari skrip di [`v1-sementara/skrip`](v1-sementara/skrip). Keluaran setiap
skrip disimpan apa adanya di [`v1-sementara/hasil/log`](v1-sementara/hasil/log). Setiap log mencatat waktu jalan,
commit repo utama, sidik data masukan, dan sidik berkas rumus.

| Skrip | Isi | Log |
|---|---|---|
| `01_kinerja.py` | RQ1, RQ2, dan kinerja RQ3 | [01_kinerja.txt](v1-sementara/hasil/log/01_kinerja.txt) |
| `02_perilaku_tools.py` | Perilaku tools dan kesamaan A vs C | [02_perilaku_tools.txt](v1-sementara/hasil/log/02_perilaku_tools.txt) |
| `03_konsistensi.py` | Konsistensi u1 vs u2 | [03_konsistensi.txt](v1-sementara/hasil/log/03_konsistensi.txt) |
| `04_ketahanan.py` | Profil horizon dan uji kepekaan ambang | [04_ketahanan.txt](v1-sementara/hasil/log/04_ketahanan.txt) |
| `05_klaim_numerik.py` | Klaim numerik RQ4 | [05_klaim_numerik.txt](v1-sementara/hasil/log/05_klaim_numerik.txt) |
| `06_token.py` | Jumlah token | [06_token.txt](v1-sementara/hasil/log/06_token.txt) |
| `07_paper_trading.py` | Simulasi paper trading | [07_paper_trading.txt](v1-sementara/hasil/log/07_paper_trading.txt) |
| `08_tabel_kasus.py` | Tabel per kasus | [08_tabel_kasus.txt](v1-sementara/hasil/log/08_tabel_kasus.txt) |
| `09_grafik.py` | Grafik SVG dari berkas CSV | [09_grafik.txt](v1-sementara/hasil/log/09_grafik.txt) |

**Sidik yang bisa dicocokkan**

- Commit repo utama: `c12192430a39400e07ce8e53548de480ea0f7f37` (27 November 2026).
- Sidik gabungan data masukan (722 berkas, hanya dibaca): `9e3a3083613cada20e5893e7cadeb43e0d8fae400f6a927dc8199b552878cdad`.
- Berkas rumus di [`v1-sementara/rumus/evaluasi`](v1-sementara/rumus/evaluasi) adalah salinan persis dari repo utama.
  Sidik SHA-256 tiga berkasnya sama dengan sidik yang tercatat di praregistrasi 26 Oktober 2026:

| Berkas | SHA-256 |
|---|---|
| `inti.py` (label dan skor) | `8714125b436e1d2903344a94728a45cba9f2621621ee03251de0788291961032` |
| `pembanding.py` (baseline) | `695e6e469d4c06642e4ad5273f860285931ddf637bc11c2ae880239e160c3311` |
| `klaim_numerik.py` (RQ4) | `87e74b1885d74e04b77f1a76f4253a50270756006beab7ea37bd5ff387e6422f` |

**Data yang bisa dicek manual** ada di [`v1-sementara/hasil/data`](v1-sementara/hasil/data).
[`tabel_kasus.csv`](v1-sementara/hasil/data/tabel_kasus.csv) memuat satu baris per kasus: return dan kunci
jawaban T+1 s.d. T+5, sinyal RSI dan momentum, serta keputusan keenam kombinasi model × kondisi.
Berita, harga mentah, dan narasi agen tidak dipublikasikan karena memuat konten pihak lain.

**Menjalankan ulang** membutuhkan akses ke repo utama yang privat:

```bash
cd v1-sementara/skrip
REPO_UTAMA=/jalur/ke/idx-stock-ai-agent-research python -B jalankan_semua.py
```

Grafik bisa dibuat ulang tanpa repo utama, karena hanya membaca berkas CSV: `python -B 09_grafik.py`.

## 10. Struktur repositori, versi, dan lisensi

```text
evaluasi-agen-react-bei/
├── README.md                    halaman ini
├── LICENSE                      lisensi MIT untuk kode
├── LICENSE-DATA                 lisensi CC BY 4.0 untuk data, grafik, dan dokumen
└── v1-sementara/
    ├── rumus/evaluasi/          salinan rumus dari repo utama (sidik sama dengan praregistrasi)
    ├── skrip/                   skrip 01–09 dan jalankan_semua.py
    └── hasil/
        ├── log/                 keluaran setiap skrip (bukti dijalankan)
        ├── data/                tabel CSV hasil perhitungan
        └── grafik/              grafik SVG versi terang dan gelap
```

| Versi | Tanggal | Isi |
|---|---|---|
| v1 sementara | 30 November 2026 | Evaluasi deskriptif data 26 Okt – 27 Nov 2026 (berlabel s.d. 20 Nov) |
| v2 final | setelah 11 Desember 2026 | Hasil resmi dari repo utama: data lengkap, uji McNemar + Holm, IK 95%, juri LLM |

Kode dirilis dengan lisensi [MIT](LICENSE). Data, grafik, dan dokumen dirilis dengan lisensi
[CC BY 4.0](LICENSE-DATA).
