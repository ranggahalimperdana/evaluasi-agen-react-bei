# Evaluasi Agen ReAct Claude vs DeepSeek pada Sinyal Saham Perbankan BEI

**Versi 1 (sementara)** · dihitung 2026-11-30 21:57:57 WIB · data resmi 26 Okt s.d. 27 Nov 2026

Repo ini berisi evaluasi sementara skripsi yang membandingkan agen *Reasoning-Acting* (ReAct) berbasis Claude dan DeepSeek dalam memberi sinyal BUY/HOLD/SELL untuk empat saham bank di Bursa Efek Indonesia (BEI). Semua hasil bisa dibaca langsung di halaman ini tanpa menjalankan program. Bukti bahwa perhitungannya benar-benar dijalankan ada di folder log. Halaman ini dibuat otomatis dari file hasil perhitungan oleh skrip `10_readme.py`, jadi angkanya selalu sama dengan file data.

## Info evaluasi

| Keterangan | Isi |
|---|---|
| Versi | v1 sementara. Versi v2 final menyusul setelah label T+5 hari terakhir lengkap (11 Desember 2026). |
| Waktu hitung | 2026-11-30 21:57:57 WIB |
| Data run resmi | 26 Okt s.d. 27 Nov 2026: 24 hari bursa, 96 kasus per model per kondisi |
| Hari yang tidak terekam | 6 November 2026 (data harga kosong saat perekaman); tidak diganti, sesuai aturan K4 praregistrasi |
| Data berlabel | 26 Okt s.d. 20 Nov 2026: 19 hari bursa, 76 kasus per model per kondisi, semuanya sudah punya label T+1 sampai T+5 |
| Data yang belum berlabel | 20 kasus (23–27 Nov); label T+5-nya lengkap antara 30 Nov dan 4 Des |
| Model | Claude Sonnet 5 (`anthropic/claude-sonnet-5`) dan DeepSeek V4-Pro (`deepseek/deepseek-v4-pro`), lewat OpenRouter |
| Pengaturan model | temperature diminta 0, reasoning effort diminta tinggi, batas 10.000 token, batas 17 langkah |
| Kondisi | A = agen dengan berita (kondisi utama); B = agen tanpa berita; C = alur tetap (non-agentik) |
| Versi prompt dan tools | `live-prompt-v2` dan `live-alat-v1`. Teksnya sama untuk kedua model. Kondisi A dan B memakai prompt sistem yang sama; kondisi C memakai prompt alur tetap dari versi yang sama. |
| Emiten | BBCA, BBRI, BMRI, BBNI |
| Label | Return harga tutup hari T ke T+h (dibulatkan 4 desimal): BUY bila > +2%, SELL bila < −2%, selain itu HOLD |
| Horizon | T+5 utama; T+1 s.d. T+4 eksploratif |
| Sumber data | Repo penelitian utama (privat), commit `c121924`, hanya dibaca |
| Data harga | Dari snapshot 27 November 2026, belum data harga final |

> **Catatan sebelum membaca**
>
> 1. Ini **hasil sementara dan deskriptif**. Uji McNemar, koreksi Holm, dan interval kepercayaan belum dihitung. Hasil resmi dihitung di repo utama sesuai rencana analisis yang ditetapkan sebelum run resmi pertama (praregistrasi 26 Oktober 2026 dan Amandemen 1 tanggal 17 November 2026), memakai data harga final yang diambil sekali setelah 11 Desember 2026.
> 2. Hasil sementara ini dilihat pada **30 November 2026**, sebelum pengumpulan data selesai dan sebelum skrip evaluasi resmi Tahap 2 ditulis. Rencana analisis tidak diubah karena hasil ini.
> 3. Data harga diambil dari snapshot 27 November 2026, belum data harga final. Di data harga periode ini tidak tercatat dividen atau pemecahan saham; pencocokan dengan keterbukaan informasi BEI belum dilakukan.
> 4. Simulasi paper trading (bagian 11) berada **di luar rancangan penelitian** dan **bukan saran investasi**.

## Daftar isi

- [1. Pertanyaan penelitian dan peta evaluasi](#1-pertanyaan-penelitian-dan-peta-evaluasi)
- [2. Daftar istilah](#2-daftar-istilah)
- [3. Ringkasan temuan sementara per RQ](#3-ringkasan-temuan-sementara-per-rq)
- [4. Status evaluasi](#4-status-evaluasi)
- [5. Evaluasi RQ1: kinerja Claude vs DeepSeek dan posisinya terhadap baseline](#5-evaluasi-rq1-kinerja-claude-vs-deepseek-dan-posisinya-terhadap-baseline)
  - [5.1 Data dan aturan penilaian (RQ1)](#51-data-dan-aturan-penilaian-rq1)
  - [5.2 Grafik Macro-F1 kondisi A dan baseline (RQ1)](#52-grafik-macro-f1-kondisi-a-dan-baseline-rq1)
  - [5.3 Tabel kinerja kondisi A dan baseline (RQ1)](#53-tabel-kinerja-kondisi-a-dan-baseline-rq1)
  - [5.4 Perbandingan berpasangan H1: Claude A vs DeepSeek A (RQ1)](#54-perbandingan-berpasangan-h1-claude-a-vs-deepseek-a-rq1)
  - [5.5 Confusion matrix kondisi A (RQ1)](#55-confusion-matrix-kondisi-a-rq1)
  - [5.6 Confusion matrix baseline (RQ1)](#56-confusion-matrix-baseline-rq1)
  - [5.7 Catatan hasil sementara RQ1](#57-catatan-hasil-sementara-rq1)
- [6. Evaluasi RQ2: pengaruh ketersediaan berita](#6-evaluasi-rq2-pengaruh-ketersediaan-berita)
  - [6.1 Rancangan (RQ2)](#61-rancangan-rq2)
  - [6.2 Tabel kinerja kondisi A dan B (RQ2)](#62-tabel-kinerja-kondisi-a-dan-b-rq2)
  - [6.3 Perbandingan berpasangan H2 dan H3 (RQ2)](#63-perbandingan-berpasangan-h2-dan-h3-rq2)
  - [6.4 Confusion matrix kondisi B (RQ2)](#64-confusion-matrix-kondisi-b-rq2)
  - [6.5 Catatan hasil sementara RQ2](#65-catatan-hasil-sementara-rq2)
- [7. Evaluasi RQ3: perilaku tools dan perbandingan dengan alur tetap](#7-evaluasi-rq3-perilaku-tools-dan-perbandingan-dengan-alur-tetap)
  - [7.1 Ringkasan pemanggilan tools (RQ3)](#71-ringkasan-pemanggilan-tools-rq3)
  - [7.2 Pola urutan pemanggilan (RQ3)](#72-pola-urutan-pemanggilan-rq3)
  - [7.3 Titik berhenti: distribusi jumlah putaran (RQ3)](#73-titik-berhenti-distribusi-jumlah-putaran-rq3)
  - [7.4 Query pencarian berita (RQ3)](#74-query-pencarian-berita-rq3)
  - [7.5 Agen (A) dibandingkan alur tetap (C) (RQ3)](#75-agen-a-dibandingkan-alur-tetap-c-rq3)
  - [7.6 Catatan hasil sementara RQ3](#76-catatan-hasil-sementara-rq3)
- [8. Evaluasi RQ4: keterlacakan justifikasi terhadap keluaran tools](#8-evaluasi-rq4-keterlacakan-justifikasi-terhadap-keluaran-tools)
  - [8.1 Cara hitung (RQ4)](#81-cara-hitung-rq4)
  - [8.2 Hasil klaim numerik (RQ4)](#82-hasil-klaim-numerik-rq4)
  - [8.3 Angka yang tidak ditemukan (RQ4)](#83-angka-yang-tidak-ditemukan-rq4)
  - [8.4 Bagian RQ4 yang belum dikerjakan](#84-bagian-rq4-yang-belum-dikerjakan)
- [9. Hasil per horizon T+1 s.d. T+5 (mendukung RQ1, RQ2, dan RQ3)](#9-hasil-per-horizon-t1-sd-t5-mendukung-rq1-rq2-dan-rq3)
  - [9.1 Cara membaca hasil per horizon](#91-cara-membaca-hasil-per-horizon)
  - [9.2 Distribusi label per horizon](#92-distribusi-label-per-horizon)
  - [9.3 Macro-F1 per horizon](#93-macro-f1-per-horizon)
  - [9.4 Akurasi per horizon](#94-akurasi-per-horizon)
  - [9.5 Perbandingan berpasangan dan posisi terhadap baseline per horizon](#95-perbandingan-berpasangan-dan-posisi-terhadap-baseline-per-horizon)
  - [9.6 Horizon T+5 (utama)](#96-horizon-t5-utama)
  - [9.7 Horizon T+1 (eksploratif)](#97-horizon-t1-eksploratif)
  - [9.8 Horizon T+2 (eksploratif)](#98-horizon-t2-eksploratif)
  - [9.9 Horizon T+3 (eksploratif)](#99-horizon-t3-eksploratif)
  - [9.10 Horizon T+4 (eksploratif)](#910-horizon-t4-eksploratif)
  - [9.11 Catatan hasil per horizon](#911-catatan-hasil-per-horizon)
- [10. Analisis pendukung lintas RQ](#10-analisis-pendukung-lintas-rq)
  - [10.1 Uji kepekaan ambang (mendukung RQ1 dan RQ2)](#101-uji-kepekaan-ambang-mendukung-rq1-dan-rq2)
  - [10.2 Konsistensi u1 vs u2 (validitas semua RQ)](#102-konsistensi-u1-vs-u2-validitas-semua-rq)
  - [10.3 Kualitas data (validitas semua RQ)](#103-kualitas-data-validitas-semua-rq)
  - [10.4 Jumlah token per kasus (tambahan, tidak dipraregistrasi)](#104-jumlah-token-per-kasus-tambahan-tidak-dipraregistrasi)
- [11. Di luar RQ: simulasi paper trading Rp1 juta per strategi per bank](#11-di-luar-rq-simulasi-paper-trading-rp1-juta-per-strategi-per-bank)
  - [11.1 Aturan umum](#111-aturan-umum)
  - [11.2 Simulasi 1: per horizon T+1 s.d. T+5 (T+5 utama)](#112-simulasi-1-per-horizon-t1-sd-t5-t5-utama)
    - [Aturan simulasi 1](#aturan-simulasi-1)
    - [Ringkasan semua horizon](#ringkasan-semua-horizon)
    - [Simulasi 1, horizon T+5 (utama)](#simulasi-1-horizon-t5-utama)
    - [Simulasi 1, horizon T+1 (eksploratif)](#simulasi-1-horizon-t1-eksploratif)
    - [Simulasi 1, horizon T+2 (eksploratif)](#simulasi-1-horizon-t2-eksploratif)
    - [Simulasi 1, horizon T+3 (eksploratif)](#simulasi-1-horizon-t3-eksploratif)
    - [Simulasi 1, horizon T+4 (eksploratif)](#simulasi-1-horizon-t4-eksploratif)
    - [Contoh hitungan satu transaksi simulasi 1](#contoh-hitungan-satu-transaksi-simulasi-1)
  - [11.3 Simulasi 2: ikut sinyal (beli saat BUY, jual saat SELL)](#113-simulasi-2-ikut-sinyal-beli-saat-buy-jual-saat-sell)
    - [Aturan simulasi 2](#aturan-simulasi-2)
    - [Hasil Rp1 juta per strategi per bank (simulasi 2)](#hasil-rp1-juta-per-strategi-per-bank-simulasi-2)
    - [Gabungan empat bank (simulasi 2)](#gabungan-empat-bank-simulasi-2)
    - [Fase rugi selama periode (simulasi 2)](#fase-rugi-selama-periode-simulasi-2)
    - [Varian aturan: HOLD diartikan jual dan keluar (simulasi 2)](#varian-aturan-hold-diartikan-jual-dan-keluar-simulasi-2)
    - [Daftar semua transaksi (simulasi 2)](#daftar-semua-transaksi-simulasi-2)
    - [Contoh hitungan manual: DeepSeek A (agen + berita), BBCA, modal Rp1.000.000 (simulasi 2)](#contoh-hitungan-manual-deepseek-a-agen--berita-bbca-modal-rp1000000-simulasi-2)
  - [11.4 Pergerakan harga empat bank](#114-pergerakan-harga-empat-bank)
  - [11.5 Catatan simulasi](#115-catatan-simulasi)
- [12. Keterbatasan hasil sementara](#12-keterbatasan-hasil-sementara)
- [13. Bukti perhitungan](#13-bukti-perhitungan)
- [14. Daftar file data](#14-daftar-file-data)
- [15. Struktur repo, versi, dan lisensi](#15-struktur-repo-versi-dan-lisensi)

## 1. Pertanyaan penelitian dan peta evaluasi

Rumusan pertanyaan penelitian (*research question*, RQ) mengikuti pra-proposal Revisi 10:

| RQ | Pertanyaan | Sifat analisis |
|---|---|---|
| RQ1 | Bagaimana perbedaan kinerja klasifikasi sinyal BUY/HOLD/SELL antara agen ReAct berbasis Claude dan DeepSeek, dan bagaimana posisi kinerja keduanya terhadap *baseline*? | Konfirmatori (uji H1) + deskriptif terhadap baseline |
| RQ2 | Bagaimana pengaruh ketersediaan berita terhadap kinerja klasifikasi masing-masing agen? | Konfirmatori (uji H2 dan H3) |
| RQ3 | Bagaimana pola pemanggilan *tools* setiap agen, dan bagaimana perbedaan keputusannya dengan alur tetap nonagentik yang membaca *snapshot* yang sama? | Eksploratif |
| RQ4 | Bagaimana keterlacakan justifikasi keputusan setiap agen terhadap keluaran *tools*? | Eksploratif |

Peta di bawah menunjukkan komponen evaluasi yang direncanakan untuk menjawab setiap RQ.

```text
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

## 2. Daftar istilah

| Istilah | Arti |
|---|---|
| Agen ReAct | LLM yang memutuskan sendiri kapan memanggil tools (data harga dan pencarian berita), berapa kali, dan kapan berhenti, sebelum memberi keputusan |
| Alur tetap (non-agentik) | Data harga dan paling banyak lima berita langsung ditempel ke prompt, lalu model menjawab satu kali tanpa memilih tools |
| Kondisi A / B / C | A = agen dengan tools harga dan berita; B = agen hanya dengan tools harga; C = alur tetap |
| Tools | Fungsi yang bisa dipanggil agen: `get_stock_data` (data harga dan indikator) dan `search_news` (pencarian berita) |
| Output tools | Data yang dikembalikan tools ke agen; di pra-proposal disebut keluaran *tools* |
| Snapshot harian | File data pasar dan berita yang direkam setiap hari bursa setelah pasar tutup; semua model dan kondisi membaca file yang sama |
| Kasus | Satu bank pada satu hari bursa |
| Label T+h | Kelas yang benar menurut perubahan harga tutup dari hari T ke h hari bursa kemudian |
| Horizon | Jarak hari bursa antara keputusan dan harga yang dipakai untuk menilainya (T+1 s.d. T+5) |
| Ambang ±2% | Batas return untuk memisahkan BUY (> +2%), SELL (< −2%), dan HOLD (di antaranya) |
| Akurasi | Proporsi keputusan yang benar |
| Precision | Dari semua tebakan satu kelas, berapa yang benar |
| Recall | Dari semua kasus satu kelas, berapa yang berhasil ditebak benar |
| F1 | Gabungan precision dan recall satu kelas (rata-rata harmonik) |
| Macro-F1 | Rata-rata F1 ketiga kelas dengan bobot sama; metrik utama karena jumlah kasus tiap kelas tidak seimbang |
| Confusion matrix | Tabel silang antara label dan keputusan |
| Baseline | Pembanding berupa aturan sederhana tanpa LLM |
| Uji McNemar eksak | Uji untuk dua pihak yang dinilai pada kasus yang sama; yang dihitung adalah kasus yang hanya benar di salah satu sisi |
| Koreksi Holm | Penyesuaian nilai p karena ada tiga uji konfirmatori sekaligus |
| IK 95% (interval kepercayaan) | Rentang ketidakpastian dari sebuah selisih |
| Block bootstrap | Mengambil ulang data per blok lima hari bursa berurutan, karena kasus pada hari berdekatan saling terkait |
| u1 / u2 | Run pertama / run ulang dengan data hari yang sama (untuk uji konsistensi) |
| Praregistrasi | Rencana analisis yang ditetapkan dan disimpan di Git sebelum run resmi pertama (26 Oktober 2026) |
| Data harga final | Data harga yang diambil satu kali setelah 11 Desember 2026 dan tidak diubah lagi; dipakai untuk label resmi |
| Ablation study | Uji dengan mencopot satu komponen; di sini tools berita dicopot (kondisi B) |
| Putaran | Satu kali agen berhenti untuk memanggil tools (satu atau beberapa sekaligus) sebelum lanjut berpikir |
| Query | Kata kunci yang ditulis agen saat memanggil `search_news` |
| Klaim numerik | Setiap angka yang ditulis agen di narasinya |
| Juri LLM | LLM lain (bukan Claude dan bukan DeepSeek) yang menilai relevansi dan koherensi narasi |
| Cohen's kappa | Ukuran kecocokan nilai juri dengan nilai manual, setelah memperhitungkan kecocokan karena kebetulan |
| Token | Satuan teks yang diproses model; dipakai sebagai ukuran biaya |
| Hash SHA-256 | Kode unik sebuah file; berubah bila isi file berubah walau sedikit, jadi bisa dipakai untuk membuktikan file-nya sama |
| Paper trading | Simulasi jual-beli tanpa uang sungguhan |
| Buy & hold | Membeli di awal lalu memegang saham sampai akhir periode |
| Simulasi per horizon | Paper trading yang menjual saham tepat h hari bursa setelah sinyal BUY (bagian 11.2) |
| Simulasi ikut sinyal | Paper trading yang membeli saat BUY dan baru menjual saat SELL (bagian 11.3) |

## 3. Ringkasan temuan sementara per RQ

| Bagian | Temuan sementara |
|---|---|
| RQ1 | Di T+5, kinerja Claude dan DeepSeek hampir sama: Macro-F1 0,203 vs 0,199; kasus yang hanya benar di Claude 8, hanya benar di DeepSeek 7. Pada Macro-F1 keduanya di atas selalu HOLD dan RSI, tetapi di bawah momentum dan selalu BUY. Pada akurasi keduanya di bawah keempat baseline. |
| RQ2 | Di T+5, pengaruh berita kecil: dengan berita, akurasi Claude naik +0,039 dan DeepSeek naik +0,066, sedangkan Macro-F1 hampir tidak berubah (−0,005 dan +0,005). |
| RQ3 | Perilakunya berbeda: DeepSeek memanggil tools 3,47 kali per run, Claude 2,12 kali. Keputusan agen sama dengan alur tetap pada 78,1% kasus (Claude) dan 61,5% kasus (DeepSeek). |
| RQ4 | Angka di narasi terlacak ke data: 98,3% (Claude) dan 98,1% (DeepSeek) cocok dengan output tools. |
| Per horizon (eksploratif) | Di T+1 sampai T+4, selisih Macro-F1 Claude A dan DeepSeek A lebih besar daripada di T+5; paling besar di T+2 (+0,094, Claude A lebih tinggi). Macro-F1 kedua agen paling rendah justru di T+5, horizon utama. Posisi terhadap baseline juga berubah: di T+1 kedua agen di atas keempat baseline. |
| Pendukung | Di semua ambang (1% sampai 3%), selisih Macro-F1 Claude A dan DeepSeek A paling besar 0,019. Keputusan DeepSeek lebih sering berubah saat dijalankan ulang (65%–75% sama) dibanding Claude (85%–90%). DeepSeek A memakai 2,2 kali token Claude A. |
| Di luar RQ | Paper trading Rp1 juta per strategi per bank. Simulasi per horizon T+5: DeepSeek A +7,77%, Claude A +6,42%, selalu BUY +3,40%. Simulasi ikut sinyal: DeepSeek A +10,59%, buy & hold +9,01%, Claude A +7,78%. Hasilnya sangat bergantung pada aturan simulasi. |

## 4. Status evaluasi

| No | Menjawab | Komponen evaluasi | Sifat | Status | Cakupan data | Hasil sementara / keterangan |
|---:|---|---|---|---|---|---|
| 1 | RQ1 | Akurasi, Macro-F1, recall per kelas, confusion matrix | Analisis utama | Selesai (sementara) | s.d. 20 Nov (76 kasus) | Macro-F1 T+5: Claude 0,203; DeepSeek 0,199 |
| 2 | RQ1 | Perbandingan dengan empat baseline | Analisis utama | Selesai (sementara) | s.d. 20 Nov (76 kasus) | Macro-F1 T+5: momentum 0,233; selalu BUY 0,222; selalu HOLD 0,170; RSI 0,169 |
| 3 | RQ1 | Uji H1: McNemar eksak dan koreksi Holm | Konfirmatori | Belum | – | Menunggu data lengkap dan skrip evaluasi resmi |
| 4 | RQ1 | Besar selisih Claude–DeepSeek dan IK 95% | Analisis utama | Sebagian | s.d. 20 Nov (76 kasus) | Selisih Macro-F1 T+5 +0,004; IK belum dihitung |
| 5 | RQ2 | Selisih kinerja kondisi A dan B per model | Analisis utama | Selesai (sementara) | s.d. 20 Nov (76 kasus) | Lihat bagian 6 |
| 6 | RQ2 | Uji H2 dan H3: McNemar eksak dan koreksi Holm | Konfirmatori | Belum | – | Menunggu data lengkap dan skrip evaluasi resmi |
| 7 | RQ2 | IK 95% selisih kondisi A dan B | Analisis utama | Belum | – | Menunggu data lengkap dan skrip evaluasi resmi |
| 8 | RQ3 | Pola pemanggilan tools (jumlah, urutan, kata kunci, titik berhenti) | Eksploratif | Selesai (sementara) | s.d. 27 Nov (96 kasus) | Lihat bagian 7 |
| 9 | RQ3 | Kesamaan keputusan agen (A) dan alur tetap (C) | Eksploratif | Selesai (sementara) | s.d. 27 Nov (96 kasus) | Claude 78,1%; DeepSeek 61,5% |
| 10 | RQ3 | Selisih kinerja agen (A) dan alur tetap (C) dengan IK 95% | Eksploratif | Sebagian | s.d. 20 Nov (76 kasus) | Selisih sudah; IK belum dihitung |
| 11 | RQ4 | Konsistensi bukti numerik (klaim numerik) | Eksploratif | Selesai (sementara) | s.d. 27 Nov | Cocok: Claude 98,3%; DeepSeek 98,1% |
| 12 | RQ4 | Skor relevansi dan koherensi oleh juri LLM | Eksploratif | Belum | – | Menunggu data lengkap; perlu memanggil API juri |
| 13 | RQ4 | Validasi juri: 25 narasi, Cohen's kappa ≥ 0,61 dan IK 95% | Eksploratif | Belum | – | Sampel diundi dari seluruh data resmi dan dinilai manual oleh peneliti |
| 14 | Pendukung | Kinerja lengkap per horizon T+1 s.d. T+4 | Eksploratif | Selesai (sementara) | s.d. 20 Nov (76 kasus) | Lihat bagian 9 |
| 15 | Pendukung | Uji kepekaan ambang 1%; 1,5%; 2,5%; 3% | Eksploratif | Sebagian | s.d. 20 Nov (76 kasus) | Baseline momentum belum, karena aturan ambangnya belum ditetapkan |
| 16 | Pendukung | Konsistensi u1 dan u2 | Eksploratif | Sebagian | 5 dari 6 hari u2 | Hari u2 1 Des belum berjalan |
| 17 | Pendukung | Audit penyedia OpenRouter | Eksploratif | Belum | – | Perlu API key OpenRouter; dijalankan dari perangkat peneliti |
| 18 | Pendukung | Kasus hilang dan jawaban tidak valid | Kontrol kualitas data | Selesai (sementara) | s.d. 27 Nov (96 kasus) | 6 Nov tidak terekam; 11 jawaban tidak valid dari 576 run |
| 19 | Pendukung | Penandaan ex-dividen dan pemecahan saham | Kontrol kualitas data | Sebagian | Data harga s.d. 27 Nov | Tidak tercatat di data harga; belum dicocokkan dengan keterbukaan informasi BEI |
| 20 | Tambahan | Biaya pemanggilan model (jumlah token) | Tambahan, tidak dipraregistrasi | Sebagian | s.d. 27 Nov (96 kasus) | Jumlah token sudah; konversi ke rupiah belum |

## 5. Evaluasi RQ1: kinerja Claude vs DeepSeek dan posisinya terhadap baseline

> **RQ1.** Bagaimana perbedaan kinerja klasifikasi sinyal BUY/HOLD/SELL antara agen ReAct berbasis Claude dan DeepSeek, dan bagaimana posisi kinerja keduanya terhadap *baseline*?

### 5.1 Data dan aturan penilaian (RQ1)

- Kasus yang dinilai: 76 per model (26 Okt s.d. 20 Nov 2026, 19 hari bursa), kondisi A, run pertama (u1), horizon T+5 dan ambang ±2%.
- Distribusi label T+5: **BUY 38, HOLD 26, SELL 12**. Separuh kasus naik lebih dari 2%.
- Jawaban tidak valid dihitung sebagai keputusan salah, tidak dibuang, dan tidak diubah menjadi HOLD.
- Semua run dijawab oleh model yang diminta (dicek di skrip 01).
- Empat baseline dinilai pada kasus yang sama:
  - **RSI**: BUY bila RSI-14 < 30, SELL bila RSI-14 > 70, selain itu HOLD. Nilai RSI-14 diambil dari snapshot hari itu, sama dengan yang diterima agen.
  - **Momentum 5 hari**: perubahan harga tutup dari T−5 ke T; BUY bila > +2%, SELL bila < −2%, selain itu HOLD.
  - **Selalu BUY** dan **selalu HOLD**: menjawab kelas yang sama untuk semua kasus.
- Hasil di horizon T+1 sampai T+4 (eksploratif) ada di bagian 9.

### 5.2 Grafik Macro-F1 kondisi A dan baseline (RQ1)

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="v1-sementara/hasil/grafik/macro_f1_t5_gelap.svg">
  <img alt="Grafik batang Macro-F1 horizon T+5 untuk agen kondisi A dan empat baseline" src="v1-sementara/hasil/grafik/macro_f1_t5_terang.svg" width="100%">
</picture>

### 5.3 Tabel kinerja kondisi A dan baseline (RQ1)

| Agen / baseline | Benar | Akurasi | Macro-F1 | Recall BUY | Recall HOLD | Recall SELL | Keputusan BUY / HOLD / SELL / tidak valid |
|---|---|---:|---:|---:|---:|---:|---|
| Claude A (agen + berita) | 21 dari 76 | 0,276 | **0,203** | 0,39 | 0,23 | 0,00 | 35 / 35 / 5 / 1 |
| DeepSeek A (agen + berita) | 20 dari 76 | 0,263 | **0,199** | 0,32 | 0,31 | 0,00 | 29 / 41 / 4 / 2 |
| RSI | 23 dari 76 | 0,303 | **0,169** | 0,03 | 0,85 | 0,00 | 3 / 70 / 3 / 0 |
| Momentum 5 hari | 22 dari 76 | 0,289 | **0,233** | 0,45 | 0,12 | 0,17 | 44 / 12 / 20 / 0 |
| Selalu BUY | 38 dari 76 | 0,500 | **0,222** | 1,00 | 0,00 | 0,00 | 76 / 0 / 0 / 0 |
| Selalu HOLD | 26 dari 76 | 0,342 | **0,170** | 0,00 | 1,00 | 0,00 | 0 / 76 / 0 / 0 |

Precision, recall, dan F1 setiap kelas untuk semua agen dan baseline ada di bagian 9.6.

### 5.4 Perbandingan berpasangan H1: Claude A vs DeepSeek A (RQ1)

| Kode | Perbandingan (kiri vs kanan) | Selisih akurasi | Selisih Macro-F1 | Hanya kiri benar | Hanya kanan benar | Keputusan sama |
|---|---|---:|---:|---:|---:|---:|
| H1 | Claude A vs DeepSeek A | +0,013 | +0,004 | 8 | 7 | 54 dari 76 |

"Hanya kiri benar" dan "hanya kanan benar" adalah kasus yang hasilnya berbeda. Dua angka inilah yang nanti dipakai uji McNemar eksak. Uji, koreksi Holm, dan IK 95% belum dihitung pada versi ini.

### 5.5 Confusion matrix kondisi A (RQ1)

| Claude A (agen + berita) | Diputuskan BUY | Diputuskan HOLD | Diputuskan SELL | Tidak valid |
|---|---:|---:|---:|---:|
| Label BUY (38) | 15 | 20 | 2 | 1 |
| Label HOLD (26) | 17 | 6 | 3 | 0 |
| Label SELL (12) | 3 | 9 | 0 | 0 |

| DeepSeek A (agen + berita) | Diputuskan BUY | Diputuskan HOLD | Diputuskan SELL | Tidak valid |
|---|---:|---:|---:|---:|
| Label BUY (38) | 12 | 22 | 3 | 1 |
| Label HOLD (26) | 17 | 8 | 1 | 0 |
| Label SELL (12) | 0 | 11 | 0 | 1 |

### 5.6 Confusion matrix baseline (RQ1)

| RSI | Diputuskan BUY | Diputuskan HOLD | Diputuskan SELL | Tidak valid |
|---|---:|---:|---:|---:|
| Label BUY (38) | 1 | 36 | 1 | 0 |
| Label HOLD (26) | 2 | 22 | 2 | 0 |
| Label SELL (12) | 0 | 12 | 0 | 0 |

| Momentum 5 hari | Diputuskan BUY | Diputuskan HOLD | Diputuskan SELL | Tidak valid |
|---|---:|---:|---:|---:|
| Label BUY (38) | 17 | 8 | 13 | 0 |
| Label HOLD (26) | 18 | 3 | 5 | 0 |
| Label SELL (12) | 9 | 1 | 2 | 0 |

| Selalu BUY | Diputuskan BUY | Diputuskan HOLD | Diputuskan SELL | Tidak valid |
|---|---:|---:|---:|---:|
| Label BUY (38) | 38 | 0 | 0 | 0 |
| Label HOLD (26) | 26 | 0 | 0 | 0 |
| Label SELL (12) | 12 | 0 | 0 | 0 |

| Selalu HOLD | Diputuskan BUY | Diputuskan HOLD | Diputuskan SELL | Tidak valid |
|---|---:|---:|---:|---:|
| Label BUY (38) | 0 | 38 | 0 | 0 |
| Label HOLD (26) | 0 | 26 | 0 | 0 |
| Label SELL (12) | 0 | 12 | 0 | 0 |

### 5.7 Catatan hasil sementara RQ1

- Selisih Claude A dan DeepSeek A kecil: akurasi +0,013, Macro-F1 +0,004. Kasus yang hanya benar di Claude A ada 8, yang hanya benar di DeepSeek A ada 7.
- Dari 38 kasus berlabel BUY, Claude A menjawab HOLD pada 20 kasus dan DeepSeek A pada 22 kasus.
- Kasus berlabel SELL yang tertebak benar: Claude A 0 dari 12, DeepSeek A 0 dari 12.
- Pada Macro-F1 kedua agen di atas selalu HOLD dan RSI, tetapi di bawah momentum dan selalu BUY. Pada akurasi keduanya di bawah keempat baseline.
- Contoh mengapa Macro-F1 dipakai sebagai metrik utama: akurasi selalu BUY 0,500 karena separuh label T+5 adalah BUY, padahal aturan ini tidak pernah menebak HOLD atau SELL; Macro-F1-nya hanya 0,222.
- Perbandingan dengan baseline hanya deskriptif, jadi tidak bisa disebut lebih baik atau lebih buruk secara bermakna.

## 6. Evaluasi RQ2: pengaruh ketersediaan berita

> **RQ2.** Bagaimana pengaruh ketersediaan berita terhadap kinerja klasifikasi masing-masing agen?

### 6.1 Rancangan (RQ2)

- Kondisi A (agen dengan berita) dibandingkan dengan kondisi B (agen tanpa tools berita) untuk setiap model, pada 76 kasus yang sama di horizon T+5. Ini *ablation study* terhadap tools berita.
- Kondisi B memakai prompt yang sama persis. Selain tidak menerima berita, agen di kondisi B juga kehilangan satu pilihan tindakan, jadi selisihnya tidak hanya mencerminkan isi berita.

### 6.2 Tabel kinerja kondisi A dan B (RQ2)

| Agen / baseline | Benar | Akurasi | Macro-F1 | Recall BUY | Recall HOLD | Recall SELL | Keputusan BUY / HOLD / SELL / tidak valid |
|---|---|---:|---:|---:|---:|---:|---|
| Claude A (agen + berita) | 21 dari 76 | 0,276 | **0,203** | 0,39 | 0,23 | 0,00 | 35 / 35 / 5 / 1 |
| Claude B (agen tanpa berita) | 18 dari 76 | 0,237 | **0,207** | 0,18 | 0,38 | 0,08 | 22 / 50 / 4 / 0 |
| DeepSeek A (agen + berita) | 20 dari 76 | 0,263 | **0,199** | 0,32 | 0,31 | 0,00 | 29 / 41 / 4 / 2 |
| DeepSeek B (agen tanpa berita) | 15 dari 76 | 0,197 | **0,194** | 0,16 | 0,27 | 0,17 | 20 / 37 / 14 / 5 |

### 6.3 Perbandingan berpasangan H2 dan H3 (RQ2)

| Kode | Perbandingan (kiri vs kanan) | Selisih akurasi | Selisih Macro-F1 | Hanya kiri benar | Hanya kanan benar | Keputusan sama |
|---|---|---:|---:|---:|---:|---:|
| H2 | Claude A vs Claude B | +0,040 | −0,005 | 9 | 6 | 53 dari 76 |
| H3 | DeepSeek A vs DeepSeek B | +0,066 | +0,005 | 12 | 7 | 49 dari 76 |

### 6.4 Confusion matrix kondisi B (RQ2)

| Claude B (agen tanpa berita) | Diputuskan BUY | Diputuskan HOLD | Diputuskan SELL | Tidak valid |
|---|---:|---:|---:|---:|
| Label BUY (38) | 7 | 29 | 2 | 0 |
| Label HOLD (26) | 15 | 10 | 1 | 0 |
| Label SELL (12) | 0 | 11 | 1 | 0 |

| DeepSeek B (agen tanpa berita) | Diputuskan BUY | Diputuskan HOLD | Diputuskan SELL | Tidak valid |
|---|---:|---:|---:|---:|
| Label BUY (38) | 6 | 20 | 8 | 4 |
| Label HOLD (26) | 14 | 7 | 4 | 1 |
| Label SELL (12) | 0 | 10 | 2 | 0 |

### 6.5 Catatan hasil sementara RQ2

- Dengan berita, akurasi Claude naik +0,039 dan DeepSeek naik +0,066, sedangkan Macro-F1 hampir tidak berubah (Claude −0,005, DeepSeek +0,005).
- Sebagian rendahnya akurasi DeepSeek B berasal dari 5 jawaban tidak valid, yang dihitung salah.
- Jawaban SELL: Claude 5 (A) dan 4 (B); DeepSeek 4 (A) dan 14 (B). SELL yang tertebak benar: Claude 0 (A) dan 1 (B); DeepSeek 0 (A) dan 2 (B).

## 7. Evaluasi RQ3: perilaku tools dan perbandingan dengan alur tetap

> **RQ3.** Bagaimana pola pemanggilan *tools* setiap agen, dan bagaimana perbedaan keputusannya dengan alur tetap nonagentik yang membaca *snapshot* yang sama?

### 7.1 Ringkasan pemanggilan tools (RQ3)

Data: semua run resmi sampai 27 Nov (96 run per model per kondisi), dibaca dari percobaan yang jawabannya disimpan. Putaran = berapa kali agen berhenti untuk memanggil tools sebelum menjawab.

| Kombinasi | Run | Panggilan tools per run | Rentang | get_stock_data per run | search_news per run | Putaran per run | Query unik | Kata per query | Mencapai batas langkah | Run yang diulang |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Claude A (agen + berita) | 96 | 2,12 | 2–4 | 1,00 | 1,12 | 1,08 | 16 | 1,6 | 0 | 7 |
| DeepSeek A (agen + berita) | 96 | 3,47 | 2–8 | 1,07 | 2,40 | 2,26 | 127 | 3,6 | 0 | 11 |
| Claude B (agen tanpa berita) | 96 | 1,00 | 1–1 | 1,00 | 0,00 | 1,00 | 0 | – | 0 | 0 |
| DeepSeek B (agen tanpa berita) | 96 | 1,91 | 1–8 | 1,91 | 0,00 | 1,91 | 0 | – | 3 | 15 |

Run yang diulang = jawaban percobaan pertama tidak valid, jadi dijalankan ulang satu kali dengan input yang sama.

### 7.2 Pola urutan pemanggilan (RQ3)

G = get_stock_data, N = search_news, tanda + = dipanggil bersamaan dalam satu putaran, tanda → = putaran berikutnya.

| Kombinasi | Pola | Jumlah run |
|---|---|---:|
| Claude A (agen + berita) | `G+N` | 89 |
| Claude A (agen + berita) | `G+N→N+N` | 4 |
| Claude A (agen + berita) | `G+N→N` | 2 |
| Claude A (agen + berita) | `G+N→N→N` | 1 |
| DeepSeek A (agen + berita) | `G+N→N` | 33 |
| DeepSeek A (agen + berita) | `G+N` | 24 |
| DeepSeek A (agen + berita) | `G+N→N→N` | 10 |
| DeepSeek A (agen + berita) | `G+N→N→N→N` | 5 |
| DeepSeek A (agen + berita) | `G+N→N+N` | 5 |
| DeepSeek A (agen + berita) | `G+N→N+N→N` | 4 |
| DeepSeek A (agen + berita) | `G+N+N+N→G` | 2 |
| DeepSeek A (agen + berita) | `G+N→G` | 2 |
| DeepSeek A (agen + berita) | `G+N→N+N→N→N` | 2 |
| DeepSeek A (agen + berita) | `G+N→N→N→N→N→N→N` | 2 |
| DeepSeek A (agen + berita) | `G+N→N+N→G→G` | 1 |
| DeepSeek A (agen + berita) | `G+N→N→N→N→N→N` | 1 |
| DeepSeek A (agen + berita) | `G+N→N→N+N` | 1 |
| DeepSeek A (agen + berita) | `G+N→N→G` | 1 |
| DeepSeek A (agen + berita) | `G+N+N→N` | 1 |
| DeepSeek A (agen + berita) | `G+N+N→N+N` | 1 |
| DeepSeek A (agen + berita) | `G+N→N→N→N→N` | 1 |
| Claude B (agen tanpa berita) | `G` | 96 |
| DeepSeek B (agen tanpa berita) | `G→G` | 44 |
| DeepSeek B (agen tanpa berita) | `G` | 41 |
| DeepSeek B (agen tanpa berita) | `G→G→G` | 4 |
| DeepSeek B (agen tanpa berita) | `G→G→G→G→G→G→G→G` | 3 |
| DeepSeek B (agen tanpa berita) | `G→G→G→G` | 2 |
| DeepSeek B (agen tanpa berita) | `G→G→G→G→G` | 2 |

### 7.3 Titik berhenti: distribusi jumlah putaran (RQ3)

| Kombinasi | 1 putaran | 2 putaran | 3 putaran | 4 putaran | 5 putaran | 6 putaran | 7 putaran | 8 putaran |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Claude A (agen + berita) | 89 | 6 | 1 | 0 | 0 | 0 | 0 | 0 |
| DeepSeek A (agen + berita) | 24 | 44 | 16 | 8 | 1 | 1 | 2 | 0 |
| Claude B (agen tanpa berita) | 96 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| DeepSeek B (agen tanpa berita) | 41 | 44 | 4 | 2 | 2 | 0 | 0 | 3 |

### 7.4 Query pencarian berita (RQ3)

**Claude A (agen + berita)**: 108 pencarian, 16 query unik. Lima belas query terbanyak:

| Query | Jumlah |
|---|---:|
| `BBCA` | 24 |
| `BBRI` | 24 |
| `BBNI` | 24 |
| `BMRI Bank Mandiri` | 17 |
| `BMRI` | 7 |
| `BNI saham` | 2 |
| `BNI saham prospek` | 1 |
| `bank saham IHSG November` | 1 |
| `BBNI saham November` | 1 |
| `BBNI rights issue dividen` | 1 |
| `BBNI saham` | 1 |
| `Bank Negara Indonesia` | 1 |
| `bank BUMN kredit 2026` | 1 |
| `BNI saham rating prospek` | 1 |
| `BBNI laba kuartal` | 1 |

Query lainnya (1 query): `BBNI saham analis target` (1).

**DeepSeek A (agen + berita)**: 230 pencarian, 127 query unik. Lima belas query terbanyak:

| Query | Jumlah |
|---|---:|
| `BBNI` | 22 |
| `BBCA Bank Central Asia` | 21 |
| `BMRI Bank Mandiri` | 21 |
| `BBRI` | 19 |
| `BBRI Bank Rakyat Indonesia` | 5 |
| `BBRI kinerja laba kredit` | 4 |
| `BBRI overbought koreksi teknikal` | 4 |
| `BBCA` | 3 |
| `BBRI laba kredit kinerja` | 3 |
| `BMRI Mandiri` | 2 |
| `BBRI rekomendasi teknikal support resistance` | 2 |
| `BMRI kinerja kuartal III 2026 laba` | 2 |
| `BBCA rekomendasi analis teknikal` | 2 |
| `BMRI rekomendasi analis target harga` | 2 |
| `BMRI kredit NPL dividen` | 2 |

Query lainnya (112 query): `BMRI rekomendasi analis November 2026` (2), `BBCA teknikal overbought koreksi` (2), `BMRI overbought teknikal koreksi` (2), `BBRI dividen buyback aksi korporasi` (2), `Bank Rakyat Indonesia laba kredit` (1), `BBRI rekomendasi saham` (1), `BMRI prospek outlook 2026` (1), `BMRI saham turun turun sentimen negatif` (1), `BBNI buyback Danantara rekomendasi` (1), `BBCA saham harga turun tekanan` (1), `BBCA fundamental dividen dana investor` (1), `BBCA rekomendasi analis target harga` (1), `BBCA koreksi anjlok sektoral MSCI` (1), `BBCA net buy domestik foreign sell` (1), `BBRI buyback` (1), `BBRI kinerja laba` (1), `BBRI asing jual tekanan` (1), `BMRI rekomendasi saham kinerja` (1), `BBNI kinerja laba rekomendasi` (1), `BBCA buyback saham sentimen` (1), `BMRI` (1), `Bank Mandiri` (1), `saham Bank Mandiri` (1), `BBCA saham melemah jual bersih asing` (1), `BBCA laba kredit kuartal III 2026` (1), `BBCA MSCI net sell asing` (1), `BBRI buyback saham` (1), `BBNI asing net sell sentimen teknikal` (1), `BBRI buyback fundamental kinerja` (1), `BBRI asing jual sentimen pasar` (1), `BBCA turun koreksi tekanan sentimen` (1), `BMRI melemah turun kredit risiko` (1), `BBNI buyback kinerja laba` (1), `BBRI kinerja fundamental laba` (1), `BRI buyback saham` (1), `BMRI kredit macet risiko penurunan saham` (1), `Bank Mandiri laba rugi kinerja 2026` (1), `BBNI Bank Negara Indonesia` (1), `BBNI buyback saham dividen` (1), `saham bank BUMN IHSG asing net sell` (1), `BBRI buyback rekomendasi analis` (1), `BRI laba kinerja 2026` (1), `BBRI turun melemah tekanan 2026` (1), `BMRI kinerja laba rugi` (1), `BBNI kinerja laba kredit prospek` (1), `BMRI laba kinerja rekomendasi` (1), `BMRI asing jual teknikal support` (1), `BBCA saham teknikal prospek` (1), `BMRI laba rugi kredit macet` (1), `BMRI dividen akuisisi right issue` (1), `BBNI prospek kinerja laba` (1), `BBNI rekomendasi analis November 2026` (1), `BBCA rekomendasi saham prospek` (1), `BBCA laba dividen kinerja 2026` (1), `BMRI kinerja laba rekomendasi saham` (1), `BMRI target harga teknikal` (1), `BBCA buyback asing net buy saham` (1), `BBRI kredit NPL mikrosegmen` (1), `BMRI saham teknikal support resistance` (1), `BBCA buyback asing net buy rebound` (1), `BMRI dividen rekomendasi analis` (1), `BBCA kinerja laba dividen 2026` (1), `BBCA rekomendasi analis saham November` (1), `BBCA buyback saham 2026` (1), `BBCA kinerja laba kredit` (1), `BBRI asing beli akumulasi` (1), `BBCA kinerja laba dividen` (1), `BBNI kredit kinerja prospek` (1), `BBCA koreksi teknikal overbought` (1), `BBRI laba kinerja fundamental` (1), `BMRI rekomendasi saham November 2026` (1), `BBCA kinerja prospek dividen` (1), `BMRI laba kredit NIM rekomendasi` (1), `BBCA kinerja laba kuartal` (1), `BBRI asing net sell tekanan` (1), `BBRI konsolidasi resistance support` (1), `BMRI asing net sell rekomendasi saham` (1), `BMRI NIM margin kinerja 2026` (1), `BRI laba kredit` (1), `BMRI saham teknikal overbought koreksi` (1), `BBNI laba kinerja 2026` (1), `BBNI rekomendasi saham` (1), `Bank Central Asia` (1), `BBCA koreksi profit taking` (1), `BBCA teknikal net buy asing November 2026` (1), `saham BMRI` (1), `Bank Mandiri laba` (1), `BBCA cum dividen ex dividen November 2026` (1), `BBRI rekomendasi analis target harga` (1), `BMRI asing jual foreign sell` (1), `BMRI laba bersih kuartal III 2026` (1), `BMRI RSI jenuh beli koreksi teknikal` (1), `BMRI net sell asing 23 November 2026` (1), `BBCA kinerja laba kredit 2026` (1), `BBRI koreksi teknikal overbought` (1), `BBRI resistance support teknikal` (1), `BMRI koreksi turun risiko` (1), `Bank Mandiri saham rekomendasi analis` (1), `BMRI overbought koreksi teknikal` (1), `BMRI profit taking koreksi harga` (1), `BBCA dividen cum date November 2026` (1), `BBCA prospek saham rekomendasi analis` (1), `BBCA kredit macet NPL kualitas aset` (1), `BBRI prospek rekomendasi analis` (1), `BBRI kredit macet NPL risiko` (1), `BBRI teknikal jenuh beli koreksi` (1), `BBRI IHSG pasar sentimen November` (1), `BMRI saham koreksi turun risiko` (1), `Bank Mandiri kredit macet NPL` (1), `BBNI laba rugi kredit` (1), `BBNI rekomendasi teknikal` (1), `BBNI overbought koreksi` (1).

### 7.5 Agen (A) dibandingkan alur tetap (C) (RQ3)

**Kesamaan keputusan** (semua 96 kasus, tanpa label): Claude 75 dari 96 (78,1%), DeepSeek 59 dari 96 (61,5%).

**Kinerja** (76 kasus berlabel, horizon T+5):

| Agen / baseline | Benar | Akurasi | Macro-F1 | Recall BUY | Recall HOLD | Recall SELL | Keputusan BUY / HOLD / SELL / tidak valid |
|---|---|---:|---:|---:|---:|---:|---|
| Claude A (agen + berita) | 21 dari 76 | 0,276 | **0,203** | 0,39 | 0,23 | 0,00 | 35 / 35 / 5 / 1 |
| Claude C (alur tetap) | 17 dari 76 | 0,224 | **0,166** | 0,26 | 0,27 | 0,00 | 28 / 46 / 1 / 1 |
| DeepSeek A (agen + berita) | 20 dari 76 | 0,263 | **0,199** | 0,32 | 0,31 | 0,00 | 29 / 41 / 4 / 2 |
| DeepSeek C (alur tetap) | 21 dari 76 | 0,276 | **0,250** | 0,37 | 0,19 | 0,17 | 40 / 29 / 7 / 0 |

| Kode | Perbandingan (kiri vs kanan) | Selisih akurasi | Selisih Macro-F1 | Hanya kiri benar | Hanya kanan benar | Keputusan sama |
|---|---|---:|---:|---:|---:|---:|
| RQ3 | Claude A vs Claude C | +0,053 | +0,037 | 7 | 3 | 58 dari 76 |
| RQ3 | DeepSeek A vs DeepSeek C | −0,013 | −0,051 | 7 | 8 | 48 dari 76 |

| Claude C (alur tetap) | Diputuskan BUY | Diputuskan HOLD | Diputuskan SELL | Tidak valid |
|---|---:|---:|---:|---:|
| Label BUY (38) | 10 | 28 | 0 | 0 |
| Label HOLD (26) | 17 | 7 | 1 | 1 |
| Label SELL (12) | 1 | 11 | 0 | 0 |

| DeepSeek C (alur tetap) | Diputuskan BUY | Diputuskan HOLD | Diputuskan SELL | Tidak valid |
|---|---:|---:|---:|---:|
| Label BUY (38) | 14 | 20 | 4 | 0 |
| Label HOLD (26) | 20 | 5 | 1 | 0 |
| Label SELL (12) | 6 | 4 | 2 | 0 |

### 7.6 Catatan hasil sementara RQ3

- Claude A memanggil get_stock_data dan search_news sekaligus dalam satu putaran lalu langsung menjawab pada 89 dari 96 run (pola `G+N`). Cara kerja ini mirip alur tetap, dan keputusan Claude A memang sama dengan alur tetap pada 78,1% kasus.
- DeepSeek A rata-rata memakai 2,26 putaran dan 2,40 pencarian berita per run (Claude A: 1,08 dan 1,12), dengan 127 query unik (Claude A: 16) dan rata-rata 3,6 kata per query (Claude A: 1,6).
- Di kondisi B, DeepSeek memanggil get_stock_data lebih dari sekali pada 55 dari 96 run. Ada 3 run yang berhenti karena mencapai batas langkah setelah 8 kali memanggil get_stock_data, dan semuanya berakhir tidak valid.
- Di T+5, Claude A lebih tinggi dari Claude C pada Macro-F1 (+0,037) dan lebih tinggi pada akurasi (+0,053); DeepSeek A lebih rendah dari DeepSeek C pada Macro-F1 (−0,051) dan lebih rendah pada akurasi (−0,013). Hasil ini dibaca sebagai perbedaan dua cara kerja (memilih informasi sendiri vs menerima informasi yang dipilihkan), bukan efek otonomi murni. IK 95% belum dihitung.

## 8. Evaluasi RQ4: keterlacakan justifikasi terhadap keluaran tools

> **RQ4.** Bagaimana keterlacakan justifikasi keputusan setiap agen terhadap keluaran *tools*?

### 8.1 Cara hitung (RQ4)

- Cakupan: narasi kondisi A pada kedua model (Amandemen 1, A1.2). Versi ini memakai narasi yang valid sampai 27 Nov.
- Setiap angka yang ditulis dengan digit dihitung sebagai satu klaim, kecuali penunjuk waktu, nomor urut, dan angka yang menjadi bagian nama indikator (misalnya RSI-14).
- Klaim dinyatakan **cocok langsung** bila sama dengan nilai di output tools sesuai jumlah desimal yang ditulis, **turunan sederhana** bila sama dengan selisih atau rasio dua nilai dari output yang sama, dan **tidak ditemukan** bila tidak keduanya.
- "Cocok" tidak berarti penalarannya benar, dan "tidak ditemukan" tidak berarti agen mengarang.

### 8.2 Hasil klaim numerik (RQ4)

| Model | Narasi | Klaim angka | Cocok langsung | Turunan sederhana | Tidak ditemukan | Proporsi cocok |
|---|---:|---:|---:|---:|---:|---:|
| Claude | 95 | 1.005 | 977 | 11 | 17 | 98,3% |
| DeepSeek | 94 | 1.122 | 1.068 | 33 | 21 | 98,1% |

Proporsi cocok = (cocok langsung + turunan sederhana) / klaim angka.

### 8.3 Angka yang tidak ditemukan (RQ4)

**Claude** (17 angka): `70` (8), `3.341` (1), `4491` (1), `5634` (1), `50` (1), `3.800` (1), `4072` (1), `3.810` (1), `2.803` (1), `24` (1)

**DeepSeek** (21 angka): `70` (8), `284,5` (1), `3.175` (1), `30` (1), `56` (1), `5.712` (1), `72` (1), `115` (1), `3.400` (1), `6,1` (1), `71` (1), `23` (1), `3.920` (1), `4.080` (1)

Angka 70 adalah batas overbought RSI yang umum dipakai. Angka ini tidak ada di output tools maupun di prompt, jadi berasal dari pengetahuan umum model. Ada juga level harga yang ditulis dengan memotong desimal, bukan membulatkan; contohnya level SL 4.491,86 dan TP 5.634,65 (BBCA, snapshot 27 Okt) ditulis 4491 dan 5634.

### 8.4 Bagian RQ4 yang belum dikerjakan

- Relevansi dan koherensi narasi dinilai pada skala 1–5 oleh juri LLM GPT-5.6 Sol (bukan Claude dan bukan DeepSeek), temperature 0.
- Penilaian juri divalidasi dengan 25 narasi yang diundi (seed 42) dari seluruh data resmi dan dinilai manual secara buta oleh peneliti, memakai Cohen's kappa dengan ambang κ ≥ 0,61 dan IK 95% bootstrap persentil (Amandemen 1, A1.3).
- Bagian ini menunggu data lengkap, karena sampel validasinya harus diundi dari seluruh data resmi.

## 9. Hasil per horizon T+1 s.d. T+5 (mendukung RQ1, RQ2, dan RQ3)

### 9.1 Cara membaca hasil per horizon

- Semua horizon memakai 76 kasus yang sama (26 Okt s.d. 20 Nov 2026), jadi hasil antarhorizon bisa dibandingkan langsung.
- Keputusan agen dan baseline tidak berubah antarhorizon; yang berubah hanya labelnya, yaitu perubahan harga tutup dari T ke T+h dengan ambang ±2% yang sama.
- **T+5 adalah horizon utama** (sama dengan bagian 5–7). T+1 sampai T+4 hanya eksploratif dan tidak dipakai untuk mengganti horizon utama.
- Rincian setiap horizon: T+5 lebih dulu (9.6), lalu T+1 sampai T+4 (9.7–9.10).

### 9.2 Distribusi label per horizon

| Horizon | Label BUY | Label HOLD | Label SELL | Total |
|---|---:|---:|---:|---:|
| T+1 | 13 | 54 | 9 | 76 |
| T+2 | 26 | 35 | 15 | 76 |
| T+3 | 32 | 27 | 17 | 76 |
| T+4 | 34 | 27 | 15 | 76 |
| T+5 (utama) | 38 | 26 | 12 | 76 |

Label BUY bertambah dari 13 di T+1 menjadi 38 di T+5, sedangkan label HOLD berkurang dari 54 menjadi 26. Karena itu akurasi selalu HOLD tinggi di T+1 (0,711) tetapi Macro-F1-nya rendah (0,277).

### 9.3 Macro-F1 per horizon

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="v1-sementara/hasil/grafik/profil_horizon_gelap.svg">
  <img alt="Grafik garis Macro-F1 dari T+1 sampai T+5 untuk Claude A, DeepSeek A, dan momentum 5 hari" src="v1-sementara/hasil/grafik/profil_horizon_terang.svg" width="100%">
</picture>

| Agen / baseline | T+1 | T+2 | T+3 | T+4 | T+5 (utama) | Tertinggi di |
|---|---:|---:|---:|---:|---:|---|
| Claude A (agen + berita) | 0,329 | 0,377 | 0,358 | 0,285 | 0,203 | T+2 |
| DeepSeek A (agen + berita) | 0,313 | 0,282 | 0,293 | 0,250 | 0,199 | T+1 |
| Claude B (agen tanpa berita) | 0,288 | 0,359 | 0,254 | 0,287 | 0,207 | T+2 |
| DeepSeek B (agen tanpa berita) | 0,339 | 0,340 | 0,344 | 0,270 | 0,194 | T+3 |
| Claude C (alur tetap) | 0,229 | 0,276 | 0,239 | 0,260 | 0,166 | T+2 |
| DeepSeek C (alur tetap) | 0,241 | 0,316 | 0,357 | 0,312 | 0,250 | T+3 |
| RSI | 0,305 | 0,293 | 0,177 | 0,176 | 0,169 | T+1 |
| Momentum 5 hari | 0,230 | 0,366 | 0,353 | 0,283 | 0,233 | T+2 |
| Selalu BUY | 0,097 | 0,170 | 0,198 | 0,206 | 0,222 | T+5 |
| Selalu HOLD | 0,277 | 0,210 | 0,175 | 0,175 | 0,170 | T+1 |

### 9.4 Akurasi per horizon

| Agen / baseline | T+1 | T+2 | T+3 | T+4 | T+5 (utama) | Tertinggi di |
|---|---:|---:|---:|---:|---:|---|
| Claude A (agen + berita) | 0,382 | 0,395 | 0,382 | 0,342 | 0,276 | T+2 |
| DeepSeek A (agen + berita) | 0,421 | 0,329 | 0,316 | 0,289 | 0,263 | T+1 |
| Claude B (agen tanpa berita) | 0,447 | 0,395 | 0,276 | 0,316 | 0,237 | T+1 |
| DeepSeek B (agen tanpa berita) | 0,408 | 0,329 | 0,329 | 0,263 | 0,197 | T+1 |
| Claude C (alur tetap) | 0,395 | 0,329 | 0,276 | 0,303 | 0,224 | T+1 |
| DeepSeek C (alur tetap) | 0,303 | 0,329 | 0,368 | 0,329 | 0,276 | T+3 |
| RSI | 0,658 | 0,474 | 0,316 | 0,316 | 0,303 | T+1 |
| Momentum 5 hari | 0,237 | 0,382 | 0,368 | 0,316 | 0,289 | T+2 |
| Selalu BUY | 0,171 | 0,342 | 0,421 | 0,447 | 0,500 | T+5 |
| Selalu HOLD | 0,711 | 0,461 | 0,355 | 0,355 | 0,342 | T+1 |

### 9.5 Perbandingan berpasangan dan posisi terhadap baseline per horizon

**Selisih Macro-F1** (kiri − kanan):

| Kode | Perbandingan | T+1 | T+2 | T+3 | T+4 | T+5 (utama) |
|---|---|---:|---:|---:|---:|---:|
| H1 | Claude A vs DeepSeek A | +0,016 | +0,094 | +0,066 | +0,034 | +0,004 |
| H2 | Claude A vs Claude B | +0,041 | +0,018 | +0,105 | −0,002 | −0,005 |
| H3 | DeepSeek A vs DeepSeek B | −0,026 | −0,058 | −0,051 | −0,020 | +0,005 |
| RQ3 | Claude A vs Claude C | +0,101 | +0,101 | +0,119 | +0,024 | +0,037 |
| RQ3 | DeepSeek A vs DeepSeek C | +0,072 | −0,034 | −0,065 | −0,062 | −0,051 |

**Selisih akurasi** (kiri − kanan):

| Kode | Perbandingan | T+1 | T+2 | T+3 | T+4 | T+5 (utama) |
|---|---|---:|---:|---:|---:|---:|
| H1 | Claude A vs DeepSeek A | −0,040 | +0,066 | +0,066 | +0,053 | +0,013 |
| H2 | Claude A vs Claude B | −0,066 | 0,000 | +0,105 | +0,026 | +0,040 |
| H3 | DeepSeek A vs DeepSeek B | +0,013 | 0,000 | −0,013 | +0,026 | +0,066 |
| RQ3 | Claude A vs Claude C | −0,013 | +0,066 | +0,105 | +0,040 | +0,053 |
| RQ3 | DeepSeek A vs DeepSeek C | +0,118 | 0,000 | −0,053 | −0,040 | −0,013 |

**Kasus yang hanya benar di kiri / hanya benar di kanan**:

| Kode | Perbandingan | T+1 | T+2 | T+3 | T+4 | T+5 (utama) |
|---|---|---:|---:|---:|---:|---:|
| H1 | Claude A vs DeepSeek A | 8 / 11 | 11 / 6 | 11 / 6 | 10 / 6 | 8 / 7 |
| H2 | Claude A vs Claude B | 8 / 13 | 10 / 10 | 12 / 4 | 9 / 7 | 9 / 6 |
| H3 | DeepSeek A vs DeepSeek B | 13 / 12 | 11 / 11 | 9 / 10 | 10 / 8 | 12 / 7 |
| RQ3 | Claude A vs Claude C | 7 / 8 | 10 / 5 | 9 / 1 | 7 / 4 | 7 / 3 |
| RQ3 | DeepSeek A vs DeepSeek C | 16 / 7 | 10 / 10 | 6 / 10 | 6 / 9 | 7 / 8 |

**Posisi Claude A dan DeepSeek A terhadap baseline (Macro-F1)**:

| Horizon | Baseline di bawah kedua agen | Baseline di antara kedua agen | Baseline di atas kedua agen |
|---|---|---|---|
| T+1 | RSI, selalu HOLD, momentum, dan selalu BUY | – | – |
| T+2 | selalu HOLD dan selalu BUY | momentum dan RSI | – |
| T+3 | selalu BUY, RSI, dan selalu HOLD | momentum | – |
| T+4 | selalu BUY, RSI, dan selalu HOLD | momentum | – |
| T+5 (utama) | selalu HOLD dan RSI | – | momentum dan selalu BUY |

### 9.6 Horizon T+5 (utama)

Distribusi label T+5: BUY 38, HOLD 26, SELL 12 (76 kasus). Distribusi keputusan sama dengan tabel di bagian 5.3 dan 6.2, karena keputusan tidak bergantung pada horizon.

#### Kinerja semua agen dan baseline di T+5

| Agen / baseline | Benar | Akurasi | Macro-F1 | P BUY | R BUY | F1 BUY | P HOLD | R HOLD | F1 HOLD | P SELL | R SELL | F1 SELL |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Claude A (agen + berita) | 21 dari 76 | 0,276 | **0,203** | 0,43 | 0,39 | 0,41 | 0,17 | 0,23 | 0,20 | 0,00 | 0,00 | 0,00 |
| DeepSeek A (agen + berita) | 20 dari 76 | 0,263 | **0,199** | 0,41 | 0,32 | 0,36 | 0,20 | 0,31 | 0,24 | 0,00 | 0,00 | 0,00 |
| Claude B (agen tanpa berita) | 18 dari 76 | 0,237 | **0,207** | 0,32 | 0,18 | 0,23 | 0,20 | 0,38 | 0,26 | 0,25 | 0,08 | 0,12 |
| DeepSeek B (agen tanpa berita) | 15 dari 76 | 0,197 | **0,194** | 0,30 | 0,16 | 0,21 | 0,19 | 0,27 | 0,22 | 0,14 | 0,17 | 0,15 |
| Claude C (alur tetap) | 17 dari 76 | 0,224 | **0,166** | 0,36 | 0,26 | 0,30 | 0,15 | 0,27 | 0,19 | 0,00 | 0,00 | 0,00 |
| DeepSeek C (alur tetap) | 21 dari 76 | 0,276 | **0,250** | 0,35 | 0,37 | 0,36 | 0,17 | 0,19 | 0,18 | 0,29 | 0,17 | 0,21 |
| RSI | 23 dari 76 | 0,303 | **0,169** | 0,33 | 0,03 | 0,05 | 0,31 | 0,85 | 0,46 | 0,00 | 0,00 | 0,00 |
| Momentum 5 hari | 22 dari 76 | 0,289 | **0,233** | 0,39 | 0,45 | 0,41 | 0,25 | 0,12 | 0,16 | 0,10 | 0,17 | 0,12 |
| Selalu BUY | 38 dari 76 | 0,500 | **0,222** | 0,50 | 1,00 | 0,67 | 0,00 | 0,00 | 0,00 | 0,00 | 0,00 | 0,00 |
| Selalu HOLD | 26 dari 76 | 0,342 | **0,170** | 0,00 | 0,00 | 0,00 | 0,34 | 1,00 | 0,51 | 0,00 | 0,00 | 0,00 |

P = precision, R = recall. Precision kelas yang tidak pernah ditebak ditulis 0.

#### Perbandingan berpasangan di T+5

| Kode | Perbandingan (kiri vs kanan) | Selisih akurasi | Selisih Macro-F1 | Hanya kiri benar | Hanya kanan benar | Keputusan sama |
|---|---|---:|---:|---:|---:|---:|
| H1 | Claude A vs DeepSeek A | +0,013 | +0,004 | 8 | 7 | 54 dari 76 |
| H2 | Claude A vs Claude B | +0,040 | −0,005 | 9 | 6 | 53 dari 76 |
| H3 | DeepSeek A vs DeepSeek B | +0,066 | +0,005 | 12 | 7 | 49 dari 76 |
| RQ3 | Claude A vs Claude C | +0,053 | +0,037 | 7 | 3 | 58 dari 76 |
| RQ3 | DeepSeek A vs DeepSeek C | −0,013 | −0,051 | 7 | 8 | 48 dari 76 |

#### Confusion matrix di T+5

| Agen / baseline | Label | Diputuskan BUY | Diputuskan HOLD | Diputuskan SELL | Tidak valid |
|---|---|---:|---:|---:|---:|
| Claude A (agen + berita) | BUY (38) | 15 | 20 | 2 | 1 |
| Claude A (agen + berita) | HOLD (26) | 17 | 6 | 3 | 0 |
| Claude A (agen + berita) | SELL (12) | 3 | 9 | 0 | 0 |
| DeepSeek A (agen + berita) | BUY (38) | 12 | 22 | 3 | 1 |
| DeepSeek A (agen + berita) | HOLD (26) | 17 | 8 | 1 | 0 |
| DeepSeek A (agen + berita) | SELL (12) | 0 | 11 | 0 | 1 |
| Claude B (agen tanpa berita) | BUY (38) | 7 | 29 | 2 | 0 |
| Claude B (agen tanpa berita) | HOLD (26) | 15 | 10 | 1 | 0 |
| Claude B (agen tanpa berita) | SELL (12) | 0 | 11 | 1 | 0 |
| DeepSeek B (agen tanpa berita) | BUY (38) | 6 | 20 | 8 | 4 |
| DeepSeek B (agen tanpa berita) | HOLD (26) | 14 | 7 | 4 | 1 |
| DeepSeek B (agen tanpa berita) | SELL (12) | 0 | 10 | 2 | 0 |
| Claude C (alur tetap) | BUY (38) | 10 | 28 | 0 | 0 |
| Claude C (alur tetap) | HOLD (26) | 17 | 7 | 1 | 1 |
| Claude C (alur tetap) | SELL (12) | 1 | 11 | 0 | 0 |
| DeepSeek C (alur tetap) | BUY (38) | 14 | 20 | 4 | 0 |
| DeepSeek C (alur tetap) | HOLD (26) | 20 | 5 | 1 | 0 |
| DeepSeek C (alur tetap) | SELL (12) | 6 | 4 | 2 | 0 |
| RSI | BUY (38) | 1 | 36 | 1 | 0 |
| RSI | HOLD (26) | 2 | 22 | 2 | 0 |
| RSI | SELL (12) | 0 | 12 | 0 | 0 |
| Momentum 5 hari | BUY (38) | 17 | 8 | 13 | 0 |
| Momentum 5 hari | HOLD (26) | 18 | 3 | 5 | 0 |
| Momentum 5 hari | SELL (12) | 9 | 1 | 2 | 0 |
| Selalu BUY | BUY (38) | 38 | 0 | 0 | 0 |
| Selalu BUY | HOLD (26) | 26 | 0 | 0 | 0 |
| Selalu BUY | SELL (12) | 12 | 0 | 0 | 0 |
| Selalu HOLD | BUY (38) | 0 | 38 | 0 | 0 |
| Selalu HOLD | HOLD (26) | 0 | 26 | 0 | 0 |
| Selalu HOLD | SELL (12) | 0 | 12 | 0 | 0 |

### 9.7 Horizon T+1 (eksploratif)

Distribusi label T+1: BUY 13, HOLD 54, SELL 9 (76 kasus). Distribusi keputusan sama dengan tabel di bagian 5.3 dan 6.2, karena keputusan tidak bergantung pada horizon.

#### Kinerja semua agen dan baseline di T+1

| Agen / baseline | Benar | Akurasi | Macro-F1 | P BUY | R BUY | F1 BUY | P HOLD | R HOLD | F1 HOLD | P SELL | R SELL | F1 SELL |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Claude A (agen + berita) | 29 dari 76 | 0,382 | **0,329** | 0,14 | 0,38 | 0,21 | 0,63 | 0,41 | 0,49 | 0,40 | 0,22 | 0,29 |
| DeepSeek A (agen + berita) | 32 dari 76 | 0,421 | **0,313** | 0,17 | 0,38 | 0,24 | 0,63 | 0,48 | 0,55 | 0,25 | 0,11 | 0,15 |
| Claude B (agen tanpa berita) | 34 dari 76 | 0,447 | **0,288** | 0,09 | 0,15 | 0,11 | 0,62 | 0,57 | 0,60 | 0,25 | 0,11 | 0,15 |
| DeepSeek B (agen tanpa berita) | 31 dari 76 | 0,408 | **0,339** | 0,10 | 0,15 | 0,12 | 0,68 | 0,46 | 0,55 | 0,29 | 0,44 | 0,35 |
| Claude C (alur tetap) | 30 dari 76 | 0,395 | **0,229** | 0,11 | 0,23 | 0,15 | 0,59 | 0,50 | 0,54 | 0,00 | 0,00 | 0,00 |
| DeepSeek C (alur tetap) | 23 dari 76 | 0,303 | **0,241** | 0,12 | 0,38 | 0,19 | 0,59 | 0,31 | 0,41 | 0,14 | 0,11 | 0,12 |
| RSI | 50 dari 76 | 0,658 | **0,305** | 0,33 | 0,08 | 0,12 | 0,70 | 0,91 | 0,79 | 0,00 | 0,00 | 0,00 |
| Momentum 5 hari | 18 dari 76 | 0,237 | **0,230** | 0,14 | 0,46 | 0,21 | 0,75 | 0,17 | 0,27 | 0,15 | 0,33 | 0,21 |
| Selalu BUY | 13 dari 76 | 0,171 | **0,097** | 0,17 | 1,00 | 0,29 | 0,00 | 0,00 | 0,00 | 0,00 | 0,00 | 0,00 |
| Selalu HOLD | 54 dari 76 | 0,711 | **0,277** | 0,00 | 0,00 | 0,00 | 0,71 | 1,00 | 0,83 | 0,00 | 0,00 | 0,00 |

P = precision, R = recall. Precision kelas yang tidak pernah ditebak ditulis 0.

#### Perbandingan berpasangan di T+1

| Kode | Perbandingan (kiri vs kanan) | Selisih akurasi | Selisih Macro-F1 | Hanya kiri benar | Hanya kanan benar | Keputusan sama |
|---|---|---:|---:|---:|---:|---:|
| H1 | Claude A vs DeepSeek A | −0,040 | +0,016 | 8 | 11 | 54 dari 76 |
| H2 | Claude A vs Claude B | −0,066 | +0,041 | 8 | 13 | 53 dari 76 |
| H3 | DeepSeek A vs DeepSeek B | +0,013 | −0,026 | 13 | 12 | 49 dari 76 |
| RQ3 | Claude A vs Claude C | −0,013 | +0,101 | 7 | 8 | 58 dari 76 |
| RQ3 | DeepSeek A vs DeepSeek C | +0,118 | +0,072 | 16 | 7 | 48 dari 76 |

#### Confusion matrix di T+1

| Agen / baseline | Label | Diputuskan BUY | Diputuskan HOLD | Diputuskan SELL | Tidak valid |
|---|---|---:|---:|---:|---:|
| Claude A (agen + berita) | BUY (13) | 5 | 7 | 0 | 1 |
| Claude A (agen + berita) | HOLD (54) | 29 | 22 | 3 | 0 |
| Claude A (agen + berita) | SELL (9) | 1 | 6 | 2 | 0 |
| DeepSeek A (agen + berita) | BUY (13) | 5 | 7 | 1 | 0 |
| DeepSeek A (agen + berita) | HOLD (54) | 24 | 26 | 2 | 2 |
| DeepSeek A (agen + berita) | SELL (9) | 0 | 8 | 1 | 0 |
| Claude B (agen tanpa berita) | BUY (13) | 2 | 11 | 0 | 0 |
| Claude B (agen tanpa berita) | HOLD (54) | 20 | 31 | 3 | 0 |
| Claude B (agen tanpa berita) | SELL (9) | 0 | 8 | 1 | 0 |
| DeepSeek B (agen tanpa berita) | BUY (13) | 2 | 7 | 2 | 2 |
| DeepSeek B (agen tanpa berita) | HOLD (54) | 18 | 25 | 8 | 3 |
| DeepSeek B (agen tanpa berita) | SELL (9) | 0 | 5 | 4 | 0 |
| Claude C (alur tetap) | BUY (13) | 3 | 10 | 0 | 0 |
| Claude C (alur tetap) | HOLD (54) | 25 | 27 | 1 | 1 |
| Claude C (alur tetap) | SELL (9) | 0 | 9 | 0 | 0 |
| DeepSeek C (alur tetap) | BUY (13) | 5 | 7 | 1 | 0 |
| DeepSeek C (alur tetap) | HOLD (54) | 32 | 17 | 5 | 0 |
| DeepSeek C (alur tetap) | SELL (9) | 3 | 5 | 1 | 0 |
| RSI | BUY (13) | 1 | 12 | 0 | 0 |
| RSI | HOLD (54) | 2 | 49 | 3 | 0 |
| RSI | SELL (9) | 0 | 9 | 0 | 0 |
| Momentum 5 hari | BUY (13) | 6 | 1 | 6 | 0 |
| Momentum 5 hari | HOLD (54) | 34 | 9 | 11 | 0 |
| Momentum 5 hari | SELL (9) | 4 | 2 | 3 | 0 |
| Selalu BUY | BUY (13) | 13 | 0 | 0 | 0 |
| Selalu BUY | HOLD (54) | 54 | 0 | 0 | 0 |
| Selalu BUY | SELL (9) | 9 | 0 | 0 | 0 |
| Selalu HOLD | BUY (13) | 0 | 13 | 0 | 0 |
| Selalu HOLD | HOLD (54) | 0 | 54 | 0 | 0 |
| Selalu HOLD | SELL (9) | 0 | 9 | 0 | 0 |

### 9.8 Horizon T+2 (eksploratif)

Distribusi label T+2: BUY 26, HOLD 35, SELL 15 (76 kasus). Distribusi keputusan sama dengan tabel di bagian 5.3 dan 6.2, karena keputusan tidak bergantung pada horizon.

#### Kinerja semua agen dan baseline di T+2

| Agen / baseline | Benar | Akurasi | Macro-F1 | P BUY | R BUY | F1 BUY | P HOLD | R HOLD | F1 HOLD | P SELL | R SELL | F1 SELL |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Claude A (agen + berita) | 30 dari 76 | 0,395 | **0,377** | 0,40 | 0,54 | 0,46 | 0,37 | 0,37 | 0,37 | 0,60 | 0,20 | 0,30 |
| DeepSeek A (agen + berita) | 25 dari 76 | 0,329 | **0,282** | 0,38 | 0,42 | 0,40 | 0,32 | 0,37 | 0,34 | 0,25 | 0,07 | 0,11 |
| Claude B (agen tanpa berita) | 30 dari 76 | 0,395 | **0,359** | 0,32 | 0,27 | 0,29 | 0,40 | 0,57 | 0,47 | 0,75 | 0,20 | 0,32 |
| DeepSeek B (agen tanpa berita) | 25 dari 76 | 0,329 | **0,340** | 0,25 | 0,19 | 0,22 | 0,38 | 0,40 | 0,39 | 0,43 | 0,40 | 0,41 |
| Claude C (alur tetap) | 25 dari 76 | 0,329 | **0,276** | 0,32 | 0,35 | 0,33 | 0,33 | 0,43 | 0,37 | 1,00 | 0,07 | 0,12 |
| DeepSeek C (alur tetap) | 25 dari 76 | 0,329 | **0,316** | 0,30 | 0,46 | 0,36 | 0,34 | 0,29 | 0,31 | 0,43 | 0,20 | 0,27 |
| RSI | 36 dari 76 | 0,474 | **0,293** | 0,67 | 0,08 | 0,14 | 0,47 | 0,94 | 0,63 | 0,33 | 0,07 | 0,11 |
| Momentum 5 hari | 29 dari 76 | 0,382 | **0,366** | 0,36 | 0,62 | 0,46 | 0,58 | 0,20 | 0,30 | 0,30 | 0,40 | 0,34 |
| Selalu BUY | 26 dari 76 | 0,342 | **0,170** | 0,34 | 1,00 | 0,51 | 0,00 | 0,00 | 0,00 | 0,00 | 0,00 | 0,00 |
| Selalu HOLD | 35 dari 76 | 0,461 | **0,210** | 0,00 | 0,00 | 0,00 | 0,46 | 1,00 | 0,63 | 0,00 | 0,00 | 0,00 |

P = precision, R = recall. Precision kelas yang tidak pernah ditebak ditulis 0.

#### Perbandingan berpasangan di T+2

| Kode | Perbandingan (kiri vs kanan) | Selisih akurasi | Selisih Macro-F1 | Hanya kiri benar | Hanya kanan benar | Keputusan sama |
|---|---|---:|---:|---:|---:|---:|
| H1 | Claude A vs DeepSeek A | +0,066 | +0,094 | 11 | 6 | 54 dari 76 |
| H2 | Claude A vs Claude B | 0,000 | +0,018 | 10 | 10 | 53 dari 76 |
| H3 | DeepSeek A vs DeepSeek B | 0,000 | −0,058 | 11 | 11 | 49 dari 76 |
| RQ3 | Claude A vs Claude C | +0,066 | +0,101 | 10 | 5 | 58 dari 76 |
| RQ3 | DeepSeek A vs DeepSeek C | 0,000 | −0,034 | 10 | 10 | 48 dari 76 |

#### Confusion matrix di T+2

| Agen / baseline | Label | Diputuskan BUY | Diputuskan HOLD | Diputuskan SELL | Tidak valid |
|---|---|---:|---:|---:|---:|
| Claude A (agen + berita) | BUY (26) | 14 | 12 | 0 | 0 |
| Claude A (agen + berita) | HOLD (35) | 19 | 13 | 2 | 1 |
| Claude A (agen + berita) | SELL (15) | 2 | 10 | 3 | 0 |
| DeepSeek A (agen + berita) | BUY (26) | 11 | 14 | 0 | 1 |
| DeepSeek A (agen + berita) | HOLD (35) | 18 | 13 | 3 | 1 |
| DeepSeek A (agen + berita) | SELL (15) | 0 | 14 | 1 | 0 |
| Claude B (agen tanpa berita) | BUY (26) | 7 | 18 | 1 | 0 |
| Claude B (agen tanpa berita) | HOLD (35) | 15 | 20 | 0 | 0 |
| Claude B (agen tanpa berita) | SELL (15) | 0 | 12 | 3 | 0 |
| DeepSeek B (agen tanpa berita) | BUY (26) | 5 | 15 | 3 | 3 |
| DeepSeek B (agen tanpa berita) | HOLD (35) | 15 | 14 | 5 | 1 |
| DeepSeek B (agen tanpa berita) | SELL (15) | 0 | 8 | 6 | 1 |
| Claude C (alur tetap) | BUY (26) | 9 | 17 | 0 | 0 |
| Claude C (alur tetap) | HOLD (35) | 19 | 15 | 0 | 1 |
| Claude C (alur tetap) | SELL (15) | 0 | 14 | 1 | 0 |
| DeepSeek C (alur tetap) | BUY (26) | 12 | 12 | 2 | 0 |
| DeepSeek C (alur tetap) | HOLD (35) | 23 | 10 | 2 | 0 |
| DeepSeek C (alur tetap) | SELL (15) | 5 | 7 | 3 | 0 |
| RSI | BUY (26) | 2 | 23 | 1 | 0 |
| RSI | HOLD (35) | 1 | 33 | 1 | 0 |
| RSI | SELL (15) | 0 | 14 | 1 | 0 |
| Momentum 5 hari | BUY (26) | 16 | 3 | 7 | 0 |
| Momentum 5 hari | HOLD (35) | 21 | 7 | 7 | 0 |
| Momentum 5 hari | SELL (15) | 7 | 2 | 6 | 0 |
| Selalu BUY | BUY (26) | 26 | 0 | 0 | 0 |
| Selalu BUY | HOLD (35) | 35 | 0 | 0 | 0 |
| Selalu BUY | SELL (15) | 15 | 0 | 0 | 0 |
| Selalu HOLD | BUY (26) | 0 | 26 | 0 | 0 |
| Selalu HOLD | HOLD (35) | 0 | 35 | 0 | 0 |
| Selalu HOLD | SELL (15) | 0 | 15 | 0 | 0 |

### 9.9 Horizon T+3 (eksploratif)

Distribusi label T+3: BUY 32, HOLD 27, SELL 17 (76 kasus). Distribusi keputusan sama dengan tabel di bagian 5.3 dan 6.2, karena keputusan tidak bergantung pada horizon.

#### Kinerja semua agen dan baseline di T+3

| Agen / baseline | Benar | Akurasi | Macro-F1 | P BUY | R BUY | F1 BUY | P HOLD | R HOLD | F1 HOLD | P SELL | R SELL | F1 SELL |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Claude A (agen + berita) | 29 dari 76 | 0,382 | **0,358** | 0,43 | 0,47 | 0,45 | 0,31 | 0,41 | 0,35 | 0,60 | 0,18 | 0,27 |
| DeepSeek A (agen + berita) | 24 dari 76 | 0,316 | **0,293** | 0,41 | 0,38 | 0,39 | 0,24 | 0,37 | 0,29 | 0,50 | 0,12 | 0,19 |
| Claude B (agen tanpa berita) | 21 dari 76 | 0,276 | **0,254** | 0,32 | 0,22 | 0,26 | 0,24 | 0,44 | 0,31 | 0,50 | 0,12 | 0,19 |
| DeepSeek B (agen tanpa berita) | 25 dari 76 | 0,329 | **0,344** | 0,35 | 0,22 | 0,27 | 0,32 | 0,44 | 0,38 | 0,43 | 0,35 | 0,39 |
| Claude C (alur tetap) | 21 dari 76 | 0,276 | **0,239** | 0,36 | 0,31 | 0,33 | 0,22 | 0,37 | 0,27 | 1,00 | 0,06 | 0,11 |
| DeepSeek C (alur tetap) | 28 dari 76 | 0,368 | **0,357** | 0,38 | 0,47 | 0,42 | 0,31 | 0,33 | 0,32 | 0,57 | 0,24 | 0,33 |
| RSI | 24 dari 76 | 0,316 | **0,177** | 0,33 | 0,03 | 0,06 | 0,33 | 0,85 | 0,47 | 0,00 | 0,00 | 0,00 |
| Momentum 5 hari | 28 dari 76 | 0,368 | **0,353** | 0,36 | 0,50 | 0,42 | 0,33 | 0,15 | 0,21 | 0,40 | 0,47 | 0,43 |
| Selalu BUY | 32 dari 76 | 0,421 | **0,198** | 0,42 | 1,00 | 0,59 | 0,00 | 0,00 | 0,00 | 0,00 | 0,00 | 0,00 |
| Selalu HOLD | 27 dari 76 | 0,355 | **0,175** | 0,00 | 0,00 | 0,00 | 0,36 | 1,00 | 0,52 | 0,00 | 0,00 | 0,00 |

P = precision, R = recall. Precision kelas yang tidak pernah ditebak ditulis 0.

#### Perbandingan berpasangan di T+3

| Kode | Perbandingan (kiri vs kanan) | Selisih akurasi | Selisih Macro-F1 | Hanya kiri benar | Hanya kanan benar | Keputusan sama |
|---|---|---:|---:|---:|---:|---:|
| H1 | Claude A vs DeepSeek A | +0,066 | +0,066 | 11 | 6 | 54 dari 76 |
| H2 | Claude A vs Claude B | +0,105 | +0,105 | 12 | 4 | 53 dari 76 |
| H3 | DeepSeek A vs DeepSeek B | −0,013 | −0,051 | 9 | 10 | 49 dari 76 |
| RQ3 | Claude A vs Claude C | +0,105 | +0,119 | 9 | 1 | 58 dari 76 |
| RQ3 | DeepSeek A vs DeepSeek C | −0,053 | −0,065 | 6 | 10 | 48 dari 76 |

#### Confusion matrix di T+3

| Agen / baseline | Label | Diputuskan BUY | Diputuskan HOLD | Diputuskan SELL | Tidak valid |
|---|---|---:|---:|---:|---:|
| Claude A (agen + berita) | BUY (32) | 15 | 14 | 2 | 1 |
| Claude A (agen + berita) | HOLD (27) | 16 | 11 | 0 | 0 |
| Claude A (agen + berita) | SELL (17) | 4 | 10 | 3 | 0 |
| DeepSeek A (agen + berita) | BUY (32) | 12 | 18 | 1 | 1 |
| DeepSeek A (agen + berita) | HOLD (27) | 16 | 10 | 1 | 0 |
| DeepSeek A (agen + berita) | SELL (17) | 1 | 13 | 2 | 1 |
| Claude B (agen tanpa berita) | BUY (32) | 7 | 24 | 1 | 0 |
| Claude B (agen tanpa berita) | HOLD (27) | 14 | 12 | 1 | 0 |
| Claude B (agen tanpa berita) | SELL (17) | 1 | 14 | 2 | 0 |
| DeepSeek B (agen tanpa berita) | BUY (32) | 7 | 16 | 5 | 4 |
| DeepSeek B (agen tanpa berita) | HOLD (27) | 12 | 12 | 3 | 0 |
| DeepSeek B (agen tanpa berita) | SELL (17) | 1 | 9 | 6 | 1 |
| Claude C (alur tetap) | BUY (32) | 10 | 22 | 0 | 0 |
| Claude C (alur tetap) | HOLD (27) | 16 | 10 | 0 | 1 |
| Claude C (alur tetap) | SELL (17) | 2 | 14 | 1 | 0 |
| DeepSeek C (alur tetap) | BUY (32) | 15 | 15 | 2 | 0 |
| DeepSeek C (alur tetap) | HOLD (27) | 17 | 9 | 1 | 0 |
| DeepSeek C (alur tetap) | SELL (17) | 8 | 5 | 4 | 0 |
| RSI | BUY (32) | 1 | 30 | 1 | 0 |
| RSI | HOLD (27) | 2 | 23 | 2 | 0 |
| RSI | SELL (17) | 0 | 17 | 0 | 0 |
| Momentum 5 hari | BUY (32) | 16 | 7 | 9 | 0 |
| Momentum 5 hari | HOLD (27) | 20 | 4 | 3 | 0 |
| Momentum 5 hari | SELL (17) | 8 | 1 | 8 | 0 |
| Selalu BUY | BUY (32) | 32 | 0 | 0 | 0 |
| Selalu BUY | HOLD (27) | 27 | 0 | 0 | 0 |
| Selalu BUY | SELL (17) | 17 | 0 | 0 | 0 |
| Selalu HOLD | BUY (32) | 0 | 32 | 0 | 0 |
| Selalu HOLD | HOLD (27) | 0 | 27 | 0 | 0 |
| Selalu HOLD | SELL (17) | 0 | 17 | 0 | 0 |

### 9.10 Horizon T+4 (eksploratif)

Distribusi label T+4: BUY 34, HOLD 27, SELL 15 (76 kasus). Distribusi keputusan sama dengan tabel di bagian 5.3 dan 6.2, karena keputusan tidak bergantung pada horizon.

#### Kinerja semua agen dan baseline di T+4

| Agen / baseline | Benar | Akurasi | Macro-F1 | P BUY | R BUY | F1 BUY | P HOLD | R HOLD | F1 HOLD | P SELL | R SELL | F1 SELL |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Claude A (agen + berita) | 26 dari 76 | 0,342 | **0,285** | 0,46 | 0,47 | 0,46 | 0,26 | 0,33 | 0,29 | 0,20 | 0,07 | 0,10 |
| DeepSeek A (agen + berita) | 22 dari 76 | 0,289 | **0,250** | 0,41 | 0,35 | 0,38 | 0,22 | 0,33 | 0,26 | 0,25 | 0,07 | 0,11 |
| Claude B (agen tanpa berita) | 24 dari 76 | 0,316 | **0,287** | 0,36 | 0,24 | 0,29 | 0,28 | 0,52 | 0,36 | 0,50 | 0,13 | 0,21 |
| DeepSeek B (agen tanpa berita) | 20 dari 76 | 0,263 | **0,270** | 0,30 | 0,18 | 0,22 | 0,27 | 0,37 | 0,31 | 0,29 | 0,27 | 0,28 |
| Claude C (alur tetap) | 23 dari 76 | 0,303 | **0,260** | 0,39 | 0,32 | 0,35 | 0,24 | 0,41 | 0,30 | 1,00 | 0,07 | 0,12 |
| DeepSeek C (alur tetap) | 25 dari 76 | 0,329 | **0,312** | 0,35 | 0,41 | 0,38 | 0,28 | 0,30 | 0,29 | 0,43 | 0,20 | 0,27 |
| RSI | 24 dari 76 | 0,316 | **0,176** | 0,33 | 0,03 | 0,05 | 0,33 | 0,85 | 0,47 | 0,00 | 0,00 | 0,00 |
| Momentum 5 hari | 24 dari 76 | 0,316 | **0,283** | 0,36 | 0,47 | 0,41 | 0,25 | 0,11 | 0,15 | 0,25 | 0,33 | 0,29 |
| Selalu BUY | 34 dari 76 | 0,447 | **0,206** | 0,45 | 1,00 | 0,62 | 0,00 | 0,00 | 0,00 | 0,00 | 0,00 | 0,00 |
| Selalu HOLD | 27 dari 76 | 0,355 | **0,175** | 0,00 | 0,00 | 0,00 | 0,36 | 1,00 | 0,52 | 0,00 | 0,00 | 0,00 |

P = precision, R = recall. Precision kelas yang tidak pernah ditebak ditulis 0.

#### Perbandingan berpasangan di T+4

| Kode | Perbandingan (kiri vs kanan) | Selisih akurasi | Selisih Macro-F1 | Hanya kiri benar | Hanya kanan benar | Keputusan sama |
|---|---|---:|---:|---:|---:|---:|
| H1 | Claude A vs DeepSeek A | +0,053 | +0,034 | 10 | 6 | 54 dari 76 |
| H2 | Claude A vs Claude B | +0,026 | −0,002 | 9 | 7 | 53 dari 76 |
| H3 | DeepSeek A vs DeepSeek B | +0,026 | −0,020 | 10 | 8 | 49 dari 76 |
| RQ3 | Claude A vs Claude C | +0,040 | +0,024 | 7 | 4 | 58 dari 76 |
| RQ3 | DeepSeek A vs DeepSeek C | −0,040 | −0,062 | 6 | 9 | 48 dari 76 |

#### Confusion matrix di T+4

| Agen / baseline | Label | Diputuskan BUY | Diputuskan HOLD | Diputuskan SELL | Tidak valid |
|---|---|---:|---:|---:|---:|
| Claude A (agen + berita) | BUY (34) | 16 | 16 | 2 | 0 |
| Claude A (agen + berita) | HOLD (27) | 15 | 9 | 2 | 1 |
| Claude A (agen + berita) | SELL (15) | 4 | 10 | 1 | 0 |
| DeepSeek A (agen + berita) | BUY (34) | 12 | 20 | 1 | 1 |
| DeepSeek A (agen + berita) | HOLD (27) | 16 | 9 | 2 | 0 |
| DeepSeek A (agen + berita) | SELL (15) | 1 | 12 | 1 | 1 |
| Claude B (agen tanpa berita) | BUY (34) | 8 | 24 | 2 | 0 |
| Claude B (agen tanpa berita) | HOLD (27) | 13 | 14 | 0 | 0 |
| Claude B (agen tanpa berita) | SELL (15) | 1 | 12 | 2 | 0 |
| DeepSeek B (agen tanpa berita) | BUY (34) | 6 | 18 | 6 | 4 |
| DeepSeek B (agen tanpa berita) | HOLD (27) | 13 | 10 | 4 | 0 |
| DeepSeek B (agen tanpa berita) | SELL (15) | 1 | 9 | 4 | 1 |
| Claude C (alur tetap) | BUY (34) | 11 | 23 | 0 | 0 |
| Claude C (alur tetap) | HOLD (27) | 15 | 11 | 0 | 1 |
| Claude C (alur tetap) | SELL (15) | 2 | 12 | 1 | 0 |
| DeepSeek C (alur tetap) | BUY (34) | 14 | 17 | 3 | 0 |
| DeepSeek C (alur tetap) | HOLD (27) | 18 | 8 | 1 | 0 |
| DeepSeek C (alur tetap) | SELL (15) | 8 | 4 | 3 | 0 |
| RSI | BUY (34) | 1 | 32 | 1 | 0 |
| RSI | HOLD (27) | 2 | 23 | 2 | 0 |
| RSI | SELL (15) | 0 | 15 | 0 | 0 |
| Momentum 5 hari | BUY (34) | 16 | 8 | 10 | 0 |
| Momentum 5 hari | HOLD (27) | 19 | 3 | 5 | 0 |
| Momentum 5 hari | SELL (15) | 9 | 1 | 5 | 0 |
| Selalu BUY | BUY (34) | 34 | 0 | 0 | 0 |
| Selalu BUY | HOLD (27) | 27 | 0 | 0 | 0 |
| Selalu BUY | SELL (15) | 15 | 0 | 0 | 0 |
| Selalu HOLD | BUY (34) | 0 | 34 | 0 | 0 |
| Selalu HOLD | HOLD (27) | 0 | 27 | 0 | 0 |
| Selalu HOLD | SELL (15) | 0 | 15 | 0 | 0 |

### 9.11 Catatan hasil per horizon

- Macro-F1 Claude A paling tinggi di T+2 (0,377) dan paling rendah di T+5 (0,203).
- Macro-F1 DeepSeek A paling tinggi di T+1 (0,313) dan paling rendah di T+5 (0,199).
- Selisih Macro-F1 Claude A dan DeepSeek A: T+1 +0,016, T+2 +0,094, T+3 +0,066, T+4 +0,034, T+5 +0,004. Selisih di T+5 paling kecil; yang paling besar ada di T+2.
- Posisi terhadap baseline ikut berubah: di T+1 kedua agen di atas keempat baseline, sedangkan di T+5 kedua agen di atas selalu HOLD dan RSI, tetapi di bawah momentum dan selalu BUY.
- Karena semua hasil ini eksploratif, perbedaan antarhorizon tidak dipakai untuk mengganti horizon utama dan tidak diuji secara statistik.

## 10. Analisis pendukung lintas RQ

### 10.1 Uji kepekaan ambang (mendukung RQ1 dan RQ2)

| Ambang | Label BUY / HOLD / SELL | Claude A | DeepSeek A | Claude B | DeepSeek B | Claude C | DeepSeek C | RSI | Selalu BUY | Selalu HOLD |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| ±1,0% | 43 / 18 / 15 | 0,192 | 0,195 | 0,206 | 0,202 | 0,164 | 0,262 | 0,143 | 0,241 | 0,128 |
| ±1,5% | 39 / 23 / 14 | 0,213 | 0,211 | 0,216 | 0,204 | 0,177 | 0,254 | 0,152 | 0,226 | 0,155 |
| ±2,0% | 38 / 26 / 12 | 0,203 | 0,199 | 0,207 | 0,194 | 0,166 | 0,250 | 0,169 | 0,222 | 0,170 |
| ±2,5% | 34 / 30 / 12 | 0,228 | 0,210 | 0,221 | 0,203 | 0,184 | 0,278 | 0,191 | 0,206 | 0,189 |
| ±3,0% | 33 / 32 / 11 | 0,247 | 0,228 | 0,239 | 0,223 | 0,201 | 0,243 | 0,202 | 0,202 | 0,198 |

Angka di tabel adalah Macro-F1 pada horizon T+5. Selisih Claude A dan DeepSeek A paling besar 0,019 di semua ambang. Momentum tidak ikut karena aturan ambangnya pada uji kepekaan belum ditetapkan.

### 10.2 Konsistensi u1 vs u2 (validitas semua RQ)

Hari u2 yang sudah berjalan: 26 Okt, 2 Nov, 11 Nov, 17 Nov, dan 24 Nov (hari u2 1 Des belum berjalan). Setiap baris berisi 20 pasangan.

| Kombinasi | Keputusan sama | Proporsi | Pasangan memuat tidak valid | Perubahan keputusan |
|---|---:|---:|---:|---|
| Claude A (agen + berita) | 18 dari 20 | 90% | 1 | BUY → TIDAK VALID (1); HOLD → SELL (1) |
| Claude B (agen tanpa berita) | 18 dari 20 | 90% | 0 | HOLD → SELL (2) |
| Claude C (alur tetap) | 17 dari 20 | 85% | 0 | HOLD → BUY (2); BUY → HOLD (1) |
| DeepSeek A (agen + berita) | 13 dari 20 | 65% | 1 | HOLD → SELL (2); SELL → HOLD (2); BUY → SELL (1); HOLD → BUY (1); BUY → HOLD (1) |
| DeepSeek B (agen tanpa berita) | 15 dari 20 | 75% | 1 | BUY → HOLD (2); SELL → HOLD (1); HOLD → SELL (1); TIDAK VALID → HOLD (1) |
| DeepSeek C (alur tetap) | 14 dari 20 | 70% | 0 | BUY → HOLD (3); HOLD → BUY (2); HOLD → SELL (1) |

Temperature diminta 0 untuk kedua model, tetapi di setiap kondisi keputusan DeepSeek lebih sering berubah saat dijalankan ulang dibanding Claude.

### 10.3 Kualitas data (validitas semua RQ)

| Kombinasi | Run (s.d. 27 Nov) | Jawaban tidak valid | Run yang diulang | Pernah mencapai batas langkah |
|---|---:|---:|---:|---:|
| Claude A (agen + berita) | 96 | 1 | 7 | 0 |
| Claude B (agen tanpa berita) | 96 | 0 | 0 | 0 |
| Claude C (alur tetap) | 96 | 1 | 5 | 0 |
| DeepSeek A (agen + berita) | 96 | 2 | 11 | 4 |
| DeepSeek B (agen tanpa berita) | 96 | 7 | 15 | 6 |
| DeepSeek C (alur tetap) | 96 | 0 | 1 | 0 |

- Hari yang tidak terekam: 6 November 2026. Sesuai aturan K4, hari itu tidak diganti, jadi data resmi paling banyak 29 hari bursa (116 kasus per model per kondisi).
- Semua run dijawab oleh model yang diminta.
- Penandaan ex-dividen dan pemecahan saham (Amandemen 1, A1.4): tidak tercatat dividen atau pemecahan saham di data harga 19 Okt – 27 Nov. Pencocokan dengan keterbukaan informasi BEI belum dilakukan. Ada berita tanggal 20 Nov tentang dividen interim BBCA; bila tanggal ex-dividennya jatuh sebelum 11 Des, kasus BBCA yang jendela T+5-nya memuat tanggal itu harus ditandai.
- Audit penyedia OpenRouter: belum dilakukan, karena perlu API key OpenRouter.

### 10.4 Jumlah token per kasus (tambahan, tidak dipraregistrasi)

| Kombinasi | Token input rata-rata | Token output rata-rata | Token reasoning rata-rata | Total rata-rata | Pernah mencapai batas langkah |
|---|---:|---:|---:|---:|---:|
| Claude A (agen + berita) | 5.524 | 1.140 | 368 | 6.664 | 0 |
| Claude B (agen tanpa berita) | 2.954 | 877 | 345 | 3.831 | 0 |
| Claude C (alur tetap) | 1.799 | 779 | 230 | 2.578 | 0 |
| DeepSeek A (agen + berita) | 10.838 | 3.924 | 3.270 | 14.762 | 4 |
| DeepSeek B (agen tanpa berita) | 4.393 | 3.371 | 2.870 | 7.764 | 6 |
| DeepSeek C (alur tetap) | 1.219 | 1.854 | 1.570 | 3.073 | 0 |

Token reasoning sudah termasuk dalam token output. DeepSeek A memakai 2,22 kali token Claude A. Dibanding alur tetap, kondisi A memakai 2,58 kali token untuk Claude dan 4,80 kali untuk DeepSeek. Run yang pernah mencapai batas langkah kehilangan catatan token panggilan terakhirnya. Konversi ke rupiah belum dilakukan.

## 11. Di luar RQ: simulasi paper trading Rp1 juta per strategi per bank

> Simulasi ini **tidak menjawab RQ mana pun** dan berada **di luar rancangan penelitian**, karena penelitian tidak mengukur kinerja portofolio. Hasilnya hanya informasi tambahan dan **bukan saran investasi**.

### 11.1 Aturan umum

- Modal **Rp1.000.000 untuk setiap strategi di setiap bank**. Setiap bank dihitung terpisah. Gabungan empat bank berarti modal Rp4.000.000 per strategi.
- Ada 10 strategi, sama dengan yang dievaluasi: enam kombinasi model × kondisi dan empat baseline.
- Saham dianggap bisa dibeli pecahan (tanpa batasan lot).
- Sinyal hari T dibuat setelah pasar tutup, jadi pembelian paling cepat di harga buka hari bursa berikutnya.
- Tanpa *short selling* (jual dulu, beli belakangan): sinyal SELL tidak pernah membuka posisi jual.
- Biaya beli 0,15% dan biaya jual 0,25% (biaya jual sudah termasuk pajak 0,1%).
- Sinyal dipakai dari 26 Okt s.d. 26 Nov 2026; transaksi berjalan 27 Okt s.d. 27 Nov 2026 (24 hari bursa). Hari tanpa sinyal (6 Nov) berarti tidak ada tindakan.
- Ada dua aturan simulasi: **simulasi 1 per horizon** (bagian 11.2) dan **simulasi 2 ikut sinyal** (bagian 11.3).

### 11.2 Simulasi 1: per horizon T+1 s.d. T+5 (T+5 utama)

#### Aturan simulasi 1

- Sinyal BUY di hari T, saat tidak sedang memegang saham bank itu: **beli di harga buka T+1, jual di harga tutup T+h**. Saham dipegang selama h hari bursa, sama dengan jendela label T+h, kecuali jeda semalam dari harga tutup T ke harga buka T+1.
- Sinyal yang muncul saat masih memegang saham tidak dipakai. Sinyal di hari jual boleh dipakai lagi, karena sudah setelah pasar tutup.
- SELL, HOLD, dan jawaban tidak valid berarti tidak membeli.
- Sinyal BUY yang hari jualnya (T+h) jatuh setelah 27 Nov tidak dipakai, jadi semua transaksi selesai paling lambat 27 Nov.
- **Selalu BUY di simulasi ini tidak sama dengan buy & hold**: saham dijual setiap h hari lalu dibeli lagi besok paginya, ada biaya di setiap transaksi, dan beberapa hari terakhir tidak dipakai karena hari jualnya lewat 27 Nov. Buy & hold yang sebenarnya ada di simulasi 2.
- Selalu HOLD tidak pernah membeli, jadi nilainya tetap Rp1.000.000 di setiap bank.

#### Ringkasan semua horizon

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="v1-sementara/hasil/grafik/paper_trading_horizon_gelap.svg">
  <img alt="Grafik garis return gabungan empat bank dari T+1 sampai T+5 untuk lima strategi, dengan garis putus-putus buy and hold" src="v1-sementara/hasil/grafik/paper_trading_horizon_terang.svg" width="100%">
</picture>

**Nilai akhir gabungan empat bank (modal Rp4.000.000 per strategi)**. Nilai tertinggi di setiap horizon ditebalkan.

| Strategi | T+1 | T+2 | T+3 | T+4 | T+5 (utama) |
|---|---:|---:|---:|---:|---:|
| Claude A (agen + berita) | Rp4.026.746 (+0,67%) | Rp4.090.902 (+2,27%) | Rp4.120.568 (+3,01%) | Rp4.093.312 (+2,33%) | Rp4.256.888 (+6,42%) |
| DeepSeek A (agen + berita) | Rp4.068.645 (+1,72%) | **Rp4.255.425 (+6,39%)** | **Rp4.262.386 (+6,56%)** | **Rp4.329.072 (+8,23%)** | **Rp4.310.758 (+7,77%)** |
| Claude B (agen tanpa berita) | Rp4.024.497 (+0,61%) | Rp4.037.111 (+0,93%) | Rp4.094.649 (+2,37%) | Rp4.090.040 (+2,25%) | Rp4.124.170 (+3,10%) |
| DeepSeek B (agen tanpa berita) | Rp4.016.141 (+0,40%) | Rp4.097.107 (+2,43%) | Rp4.151.029 (+3,78%) | Rp4.177.964 (+4,45%) | Rp4.177.172 (+4,43%) |
| Claude C (alur tetap) | Rp4.051.884 (+1,30%) | Rp4.105.238 (+2,63%) | Rp4.112.226 (+2,81%) | Rp4.190.672 (+4,77%) | Rp4.136.189 (+3,40%) |
| DeepSeek C (alur tetap) | Rp3.985.463 (−0,36%) | Rp4.056.438 (+1,41%) | Rp4.184.422 (+4,61%) | Rp4.239.892 (+6,00%) | Rp4.242.068 (+6,05%) |
| RSI | **Rp4.070.321 (+1,76%)** | Rp4.121.677 (+3,04%) | Rp4.065.815 (+1,65%) | Rp4.100.273 (+2,51%) | Rp4.095.108 (+2,38%) |
| Momentum 5 hari | Rp3.962.551 (−0,94%) | Rp4.146.816 (+3,67%) | Rp4.140.255 (+3,51%) | Rp4.135.948 (+3,40%) | Rp4.244.522 (+6,11%) |
| Selalu BUY | Rp3.844.316 (−3,89%) | Rp4.108.692 (+2,72%) | Rp4.184.104 (+4,60%) | Rp4.201.695 (+5,04%) | Rp4.135.839 (+3,40%) |
| Selalu HOLD | Rp4.000.000 (0,00%) | Rp4.000.000 (0,00%) | Rp4.000.000 (0,00%) | Rp4.000.000 (0,00%) | Rp4.000.000 (0,00%) |

**Jumlah transaksi (yang rugi dalam kurung)**:

| Strategi | T+1 | T+2 | T+3 | T+4 | T+5 (utama) |
|---|---:|---:|---:|---:|---:|
| Claude A (agen + berita) | 36 (19) | 21 (11) | 18 (6) | 13 (6) | 12 (3) |
| DeepSeek A (agen + berita) | 30 (15) | 19 (8) | 17 (7) | 13 (3) | 11 (1) |
| Claude B (agen tanpa berita) | 22 (11) | 14 (6) | 11 (5) | 8 (3) | 6 (2) |
| DeepSeek B (agen tanpa berita) | 21 (11) | 15 (8) | 12 (6) | 10 (2) | 9 (1) |
| Claude C (alur tetap) | 28 (14) | 18 (8) | 15 (6) | 11 (3) | 9 (2) |
| DeepSeek C (alur tetap) | 43 (22) | 25 (11) | 20 (8) | 17 (6) | 12 (5) |
| RSI | 3 (1) | 2 (0) | 2 (1) | 2 (0) | 2 (0) |
| Momentum 5 hari | 48 (26) | 29 (14) | 19 (8) | 14 (6) | 14 (5) |
| Selalu BUY | 92 (49) | 48 (22) | 28 (13) | 24 (10) | 16 (8) |
| Selalu HOLD | 0 (0) | 0 (0) | 0 (0) | 0 (0) | 0 (0) |

Di T+5, urutan return gabungan: DeepSeek A (agen + berita) +7,77%; Claude A (agen + berita) +6,42%; Momentum 5 hari +6,11%; DeepSeek C (alur tetap) +6,05%; DeepSeek B (agen tanpa berita) +4,43%; Claude C (alur tetap) +3,40%; Selalu BUY +3,40%; Claude B (agen tanpa berita) +3,10%; RSI +2,38%; Selalu HOLD 0,00%. Tidak ada strategi di simulasi 1, di horizon mana pun, yang melampaui buy & hold pada simulasi 2 (+9,01%).

#### Simulasi 1, horizon T+5 (utama)

**Nilai akhir Rp1.000.000 per strategi per bank, horizon T+5**

| Strategi | BBCA | BBRI | BMRI | BBNI | Gabungan 4 bank (modal Rp4 juta) |
|---|---:|---:|---:|---:|---:|
| Claude A (agen + berita) | Rp1.232.905 (+23,29%) | Rp1.050.964 (+5,10%) | Rp994.814 (−0,52%) | Rp978.205 (−2,18%) | Rp4.256.888 (+6,42%) |
| DeepSeek A (agen + berita) | Rp1.156.724 (+15,67%) | Rp1.018.284 (+1,83%) | Rp1.106.886 (+10,69%) | Rp1.028.865 (+2,89%) | Rp4.310.758 (+7,77%) |
| Claude B (agen tanpa berita) | Rp1.075.499 (+7,55%) | Rp1.024.897 (+2,49%) | Rp990.898 (−0,91%) | Rp1.032.876 (+3,29%) | Rp4.124.170 (+3,10%) |
| DeepSeek B (agen tanpa berita) | Rp1.100.650 (+10,06%) | Rp1.024.897 (+2,49%) | Rp1.022.761 (+2,28%) | Rp1.028.865 (+2,89%) | Rp4.177.172 (+4,43%) |
| Claude C (alur tetap) | Rp1.080.519 (+8,05%) | Rp1.000.032 (0,00%) | Rp1.022.761 (+2,28%) | Rp1.032.876 (+3,29%) | Rp4.136.189 (+3,40%) |
| DeepSeek C (alur tetap) | Rp1.176.667 (+17,67%) | Rp1.056.299 (+5,63%) | Rp1.034.696 (+3,47%) | Rp974.406 (−2,56%) | Rp4.242.068 (+6,05%) |
| RSI | Rp1.095.108 (+9,51%) | Rp1.000.000 (tidak pernah beli) | Rp1.000.000 (tidak pernah beli) | Rp1.000.000 (tidak pernah beli) | Rp4.095.108 (+2,38%) |
| Momentum 5 hari | Rp1.175.240 (+17,52%) | Rp1.056.299 (+5,63%) | Rp994.814 (−0,52%) | Rp1.018.169 (+1,82%) | Rp4.244.522 (+6,11%) |
| Selalu BUY | Rp1.119.871 (+11,99%) | Rp1.045.234 (+4,52%) | Rp978.828 (−2,12%) | Rp991.906 (−0,81%) | Rp4.135.839 (+3,40%) |
| Selalu HOLD | Rp1.000.000 (tidak pernah beli) | Rp1.000.000 (tidak pernah beli) | Rp1.000.000 (tidak pernah beli) | Rp1.000.000 (tidak pernah beli) | Rp4.000.000 (0,00%) |

**Statistik transaksi, horizon T+5**

| Strategi | Transaksi | Untung | Rugi | BUY dipakai | BUY tidak dipakai: masih memegang | BUY tidak dipakai: lewat 27 Nov | Hari pegang (dari 96) | Total biaya | Nilai gabungan terendah |
|---|---:|---:|---:|---|---:|---:|---:|---:|---|
| Claude A (agen + berita) | 12 | 9 | 3 | 12 dari 36 | 23 | 1 | 60 (62,5%) | Rp49.281 | Rp3.885.629 (5 Nov) |
| DeepSeek A (agen + berita) | 11 | 10 | 1 | 11 dari 30 | 18 | 1 | 55 (57,3%) | Rp46.635 | Rp3.987.941 (27 Okt) |
| Claude B (agen tanpa berita) | 6 | 4 | 2 | 6 dari 22 | 16 | 0 | 30 (31,2%) | Rp24.617 | Rp3.987.218 (11 Nov) |
| DeepSeek B (agen tanpa berita) | 9 | 8 | 1 | 9 dari 21 | 11 | 1 | 45 (46,9%) | Rp37.147 | Rp3.987.941 (27 Okt) |
| Claude C (alur tetap) | 9 | 7 | 2 | 9 dari 28 | 19 | 0 | 45 (46,9%) | Rp36.709 | Rp3.965.300 (11 Nov) |
| DeepSeek C (alur tetap) | 12 | 7 | 5 | 12 dari 43 | 28 | 3 | 60 (62,5%) | Rp49.667 | Rp3.907.275 (29 Okt) |
| RSI | 2 | 2 | 0 | 2 dari 3 | 1 | 0 | 10 (10,4%) | Rp8.263 | Rp3.987.941 (27 Okt) |
| Momentum 5 hari | 14 | 9 | 5 | 14 dari 48 | 30 | 4 | 70 (72,9%) | Rp57.318 | Rp3.862.209 (29 Okt) |
| Selalu BUY | 16 | 8 | 8 | 16 dari 92 | 60 | 16 | 80 (83,3%) | Rp64.324 | Rp3.699.231 (3 Nov) |
| Selalu HOLD | 0 | 0 | 0 | 0 dari 0 | 0 | 0 | 0 (0,0%) | Rp0 | Rp4.000.000 (26 Okt) |

Hari pegang = jumlah hari bursa saat saham dipegang, dijumlah untuk empat bank (paling banyak 24 × 4 = 96).

**Daftar semua transaksi, horizon T+5**

| No | Strategi | Bank | Sinyal | Label T+5 (return T ke T+5) | Beli (harga buka) | Jual (harga tutup) | Return |
|---:|---|---|---|---|---|---|---:|
| 1 | Claude A (agen + berita) | BBCA | 4 Nov | BUY (+8,01%) | 5 Nov @ 5.050 | 11 Nov @ 5.325 | +5,02% |
| 2 | Claude A (agen + berita) | BBCA | 11 Nov | BUY (+7,98%) | 12 Nov @ 5.325 | 18 Nov @ 5.750 | +7,55% |
| 3 | Claude A (agen + berita) | BBCA | 20 Nov | BUY (+8,11%) | 23 Nov @ 5.475 | 27 Nov @ 6.000 | +9,15% |
| 4 | Claude A (agen + berita) | BBRI | 4 Nov | BUY (+6,32%) | 5 Nov @ 2.760 | 11 Nov @ 2.860 | +3,21% |
| 5 | Claude A (agen + berita) | BBRI | 12 Nov | HOLD (+1,98%) | 13 Nov @ 3.030 | 19 Nov @ 3.090 | +1,57% |
| 6 | Claude A (agen + berita) | BBRI | 19 Nov | HOLD (−0,32%) | 20 Nov @ 3.060 | 26 Nov @ 3.080 | +0,25% |
| 7 | Claude A (agen + berita) | BMRI | 26 Okt | SELL (−5,37%) | 27 Okt @ 3.880 | 2 Nov @ 3.700 | −5,02% |
| 8 | Claude A (agen + berita) | BMRI | 10 Nov | BUY (+5,07%) | 11 Nov @ 3.760 | 17 Nov @ 3.940 | +4,37% |
| 9 | Claude A (agen + berita) | BMRI | 17 Nov | HOLD (+1,27%) | 18 Nov @ 3.960 | 24 Nov @ 3.990 | +0,36% |
| 10 | Claude A (agen + berita) | BBNI | 26 Okt | SELL (−5,19%) | 27 Okt @ 3.460 | 2 Nov @ 3.290 | −5,29% |
| 11 | Claude A (agen + berita) | BBNI | 9 Nov | BUY (+6,51%) | 10 Nov @ 3.400 | 16 Nov @ 3.600 | +5,46% |
| 12 | Claude A (agen + berita) | BBNI | 16 Nov | HOLD (−1,67%) | 17 Nov @ 3.600 | 23 Nov @ 3.540 | −2,06% |
| 13 | DeepSeek A (agen + berita) | BBCA | 26 Okt | HOLD (+0,81%) | 27 Okt @ 4.940 | 2 Nov @ 4.980 | +0,41% |
| 14 | DeepSeek A (agen + berita) | BBCA | 3 Nov | BUY (+9,50%) | 4 Nov @ 4.840 | 10 Nov @ 5.300 | +9,07% |
| 15 | DeepSeek A (agen + berita) | BBCA | 10 Nov | BUY (+3,77%) | 11 Nov @ 5.350 | 17 Nov @ 5.500 | +2,39% |
| 16 | DeepSeek A (agen + berita) | BBCA | 17 Nov | BUY (+5,45%) | 18 Nov @ 5.600 | 24 Nov @ 5.800 | +3,16% |
| 17 | DeepSeek A (agen + berita) | BBRI | 12 Nov | HOLD (+1,98%) | 13 Nov @ 3.030 | 19 Nov @ 3.090 | +1,57% |
| 18 | DeepSeek A (agen + berita) | BBRI | 19 Nov | HOLD (−0,32%) | 20 Nov @ 3.060 | 26 Nov @ 3.080 | +0,25% |
| 19 | DeepSeek A (agen + berita) | BMRI | 5 Nov | BUY (+7,76%) | 6 Nov @ 3.580 | 12 Nov @ 3.890 | +8,23% |
| 20 | DeepSeek A (agen + berita) | BMRI | 12 Nov | HOLD (+0,51%) | 13 Nov @ 3.890 | 19 Nov @ 3.910 | +0,11% |
| 21 | DeepSeek A (agen + berita) | BMRI | 19 Nov | BUY (+2,05%) | 20 Nov @ 3.890 | 26 Nov @ 3.990 | +2,16% |
| 22 | DeepSeek A (agen + berita) | BBNI | 5 Nov | BUY (+4,52%) | 6 Nov @ 3.290 | 12 Nov @ 3.470 | +5,05% |
| 23 | DeepSeek A (agen + berita) | BBNI | 16 Nov | HOLD (−1,67%) | 17 Nov @ 3.600 | 23 Nov @ 3.540 | −2,06% |
| 24 | Claude B (agen tanpa berita) | BBCA | 11 Nov | BUY (+7,98%) | 12 Nov @ 5.325 | 18 Nov @ 5.750 | +7,55% |
| 25 | Claude B (agen tanpa berita) | BBRI | 12 Nov | HOLD (+1,98%) | 13 Nov @ 3.030 | 19 Nov @ 3.090 | +1,57% |
| 26 | Claude B (agen tanpa berita) | BBRI | 20 Nov | HOLD (+0,65%) | 23 Nov @ 3.060 | 27 Nov @ 3.100 | +0,90% |
| 27 | Claude B (agen tanpa berita) | BMRI | 16 Nov | HOLD (−0,51%) | 17 Nov @ 3.900 | 23 Nov @ 3.880 | −0,91% |
| 28 | Claude B (agen tanpa berita) | BBNI | 9 Nov | BUY (+6,51%) | 10 Nov @ 3.400 | 16 Nov @ 3.600 | +5,46% |
| 29 | Claude B (agen tanpa berita) | BBNI | 16 Nov | HOLD (−1,67%) | 17 Nov @ 3.600 | 23 Nov @ 3.540 | −2,06% |
| 30 | DeepSeek B (agen tanpa berita) | BBCA | 26 Okt | HOLD (+0,81%) | 27 Okt @ 4.940 | 2 Nov @ 4.980 | +0,41% |
| 31 | DeepSeek B (agen tanpa berita) | BBCA | 3 Nov | BUY (+9,50%) | 4 Nov @ 4.840 | 10 Nov @ 5.300 | +9,07% |
| 32 | DeepSeek B (agen tanpa berita) | BBCA | 13 Nov | HOLD (+0,91%) | 16 Nov @ 5.500 | 20 Nov @ 5.550 | +0,51% |
| 33 | DeepSeek B (agen tanpa berita) | BBRI | 12 Nov | HOLD (+1,98%) | 13 Nov @ 3.030 | 19 Nov @ 3.090 | +1,57% |
| 34 | DeepSeek B (agen tanpa berita) | BBRI | 20 Nov | HOLD (+0,65%) | 23 Nov @ 3.060 | 27 Nov @ 3.100 | +0,90% |
| 35 | DeepSeek B (agen tanpa berita) | BMRI | 12 Nov | HOLD (+0,51%) | 13 Nov @ 3.890 | 19 Nov @ 3.910 | +0,11% |
| 36 | DeepSeek B (agen tanpa berita) | BMRI | 19 Nov | BUY (+2,05%) | 20 Nov @ 3.890 | 26 Nov @ 3.990 | +2,16% |
| 37 | DeepSeek B (agen tanpa berita) | BBNI | 5 Nov | BUY (+4,52%) | 6 Nov @ 3.290 | 12 Nov @ 3.470 | +5,05% |
| 38 | DeepSeek B (agen tanpa berita) | BBNI | 16 Nov | HOLD (−1,67%) | 17 Nov @ 3.600 | 23 Nov @ 3.540 | −2,06% |
| 39 | Claude C (alur tetap) | BBCA | 9 Nov | BUY (+5,16%) | 10 Nov @ 5.325 | 16 Nov @ 5.600 | +4,74% |
| 40 | Claude C (alur tetap) | BBCA | 17 Nov | BUY (+5,45%) | 18 Nov @ 5.600 | 24 Nov @ 5.800 | +3,16% |
| 41 | Claude C (alur tetap) | BBRI | 26 Okt | SELL (−3,09%) | 27 Okt @ 2.860 | 2 Nov @ 2.820 | −1,79% |
| 42 | Claude C (alur tetap) | BBRI | 12 Nov | HOLD (+1,98%) | 13 Nov @ 3.030 | 19 Nov @ 3.090 | +1,57% |
| 43 | Claude C (alur tetap) | BBRI | 19 Nov | HOLD (−0,32%) | 20 Nov @ 3.060 | 26 Nov @ 3.080 | +0,25% |
| 44 | Claude C (alur tetap) | BMRI | 12 Nov | HOLD (+0,51%) | 13 Nov @ 3.890 | 19 Nov @ 3.910 | +0,11% |
| 45 | Claude C (alur tetap) | BMRI | 19 Nov | BUY (+2,05%) | 20 Nov @ 3.890 | 26 Nov @ 3.990 | +2,16% |
| 46 | Claude C (alur tetap) | BBNI | 9 Nov | BUY (+6,51%) | 10 Nov @ 3.400 | 16 Nov @ 3.600 | +5,46% |
| 47 | Claude C (alur tetap) | BBNI | 16 Nov | HOLD (−1,67%) | 17 Nov @ 3.600 | 23 Nov @ 3.540 | −2,06% |
| 48 | DeepSeek C (alur tetap) | BBCA | 26 Okt | HOLD (+0,81%) | 27 Okt @ 4.940 | 2 Nov @ 4.980 | +0,41% |
| 49 | DeepSeek C (alur tetap) | BBCA | 3 Nov | BUY (+9,50%) | 4 Nov @ 4.840 | 10 Nov @ 5.300 | +9,07% |
| 50 | DeepSeek C (alur tetap) | BBCA | 10 Nov | BUY (+3,77%) | 11 Nov @ 5.350 | 17 Nov @ 5.500 | +2,39% |
| 51 | DeepSeek C (alur tetap) | BBCA | 19 Nov | BUY (+4,42%) | 20 Nov @ 5.600 | 26 Nov @ 5.900 | +4,94% |
| 52 | DeepSeek C (alur tetap) | BBRI | 26 Okt | SELL (−3,09%) | 27 Okt @ 2.860 | 2 Nov @ 2.820 | −1,79% |
| 53 | DeepSeek C (alur tetap) | BBRI | 10 Nov | BUY (+9,93%) | 11 Nov @ 2.850 | 17 Nov @ 3.100 | +8,34% |
| 54 | DeepSeek C (alur tetap) | BBRI | 17 Nov | HOLD (0,00%) | 18 Nov @ 3.110 | 24 Nov @ 3.100 | −0,72% |
| 55 | DeepSeek C (alur tetap) | BMRI | 9 Nov | BUY (+5,12%) | 10 Nov @ 3.720 | 16 Nov @ 3.900 | +4,42% |
| 56 | DeepSeek C (alur tetap) | BMRI | 16 Nov | HOLD (−0,51%) | 17 Nov @ 3.900 | 23 Nov @ 3.880 | −0,91% |
| 57 | DeepSeek C (alur tetap) | BBNI | 26 Okt | SELL (−5,19%) | 27 Okt @ 3.460 | 2 Nov @ 3.290 | −5,29% |
| 58 | DeepSeek C (alur tetap) | BBNI | 5 Nov | BUY (+4,52%) | 6 Nov @ 3.290 | 12 Nov @ 3.470 | +5,05% |
| 59 | DeepSeek C (alur tetap) | BBNI | 16 Nov | HOLD (−1,67%) | 17 Nov @ 3.600 | 23 Nov @ 3.540 | −2,06% |
| 60 | RSI | BBCA | 26 Okt | HOLD (+0,81%) | 27 Okt @ 4.940 | 2 Nov @ 4.980 | +0,41% |
| 61 | RSI | BBCA | 3 Nov | BUY (+9,50%) | 4 Nov @ 4.840 | 10 Nov @ 5.300 | +9,07% |
| 62 | Momentum 5 hari | BBCA | 26 Okt | HOLD (+0,81%) | 27 Okt @ 4.940 | 2 Nov @ 4.980 | +0,41% |
| 63 | Momentum 5 hari | BBCA | 5 Nov | BUY (+6,83%) | 6 Nov @ 5.025 | 12 Nov @ 5.475 | +8,52% |
| 64 | Momentum 5 hari | BBCA | 12 Nov | BUY (+3,20%) | 13 Nov @ 5.475 | 19 Nov @ 5.650 | +2,78% |
| 65 | Momentum 5 hari | BBCA | 19 Nov | BUY (+4,42%) | 20 Nov @ 5.600 | 26 Nov @ 5.900 | +4,94% |
| 66 | Momentum 5 hari | BBRI | 26 Okt | SELL (−3,09%) | 27 Okt @ 2.860 | 2 Nov @ 2.820 | −1,79% |
| 67 | Momentum 5 hari | BBRI | 10 Nov | BUY (+9,93%) | 11 Nov @ 2.850 | 17 Nov @ 3.100 | +8,34% |
| 68 | Momentum 5 hari | BBRI | 17 Nov | HOLD (0,00%) | 18 Nov @ 3.110 | 24 Nov @ 3.100 | −0,72% |
| 69 | Momentum 5 hari | BMRI | 26 Okt | SELL (−5,37%) | 27 Okt @ 3.880 | 2 Nov @ 3.700 | −5,02% |
| 70 | Momentum 5 hari | BMRI | 10 Nov | BUY (+5,07%) | 11 Nov @ 3.760 | 17 Nov @ 3.940 | +4,37% |
| 71 | Momentum 5 hari | BMRI | 17 Nov | HOLD (+1,27%) | 18 Nov @ 3.960 | 24 Nov @ 3.990 | +0,36% |
| 72 | Momentum 5 hari | BBNI | 26 Okt | SELL (−5,19%) | 27 Okt @ 3.460 | 2 Nov @ 3.290 | −5,29% |
| 73 | Momentum 5 hari | BBNI | 5 Nov | BUY (+4,52%) | 6 Nov @ 3.290 | 12 Nov @ 3.470 | +5,05% |
| 74 | Momentum 5 hari | BBNI | 12 Nov | BUY (+3,17%) | 13 Nov @ 3.480 | 19 Nov @ 3.580 | +2,46% |
| 75 | Momentum 5 hari | BBNI | 19 Nov | HOLD (0,00%) | 20 Nov @ 3.570 | 26 Nov @ 3.580 | −0,12% |
| 76 | Selalu BUY | BBCA | 26 Okt | HOLD (+0,81%) | 27 Okt @ 4.940 | 2 Nov @ 4.980 | +0,41% |
| 77 | Selalu BUY | BBCA | 2 Nov | BUY (+6,93%) | 3 Nov @ 5.050 | 9 Nov @ 5.325 | +5,02% |
| 78 | Selalu BUY | BBCA | 9 Nov | BUY (+5,16%) | 10 Nov @ 5.325 | 16 Nov @ 5.600 | +4,74% |
| 79 | Selalu BUY | BBCA | 16 Nov | HOLD (+1,34%) | 17 Nov @ 5.575 | 23 Nov @ 5.675 | +1,39% |
| 80 | Selalu BUY | BBRI | 26 Okt | SELL (−3,09%) | 27 Okt @ 2.860 | 2 Nov @ 2.820 | −1,79% |
| 81 | Selalu BUY | BBRI | 2 Nov | HOLD (0,00%) | 3 Nov @ 2.840 | 9 Nov @ 2.820 | −1,10% |
| 82 | Selalu BUY | BBRI | 9 Nov | BUY (+9,93%) | 10 Nov @ 2.830 | 16 Nov @ 3.100 | +9,10% |
| 83 | Selalu BUY | BBRI | 16 Nov | HOLD (−0,97%) | 17 Nov @ 3.100 | 23 Nov @ 3.070 | −1,36% |
| 84 | Selalu BUY | BMRI | 26 Okt | SELL (−5,37%) | 27 Okt @ 3.880 | 2 Nov @ 3.700 | −5,02% |
| 85 | Selalu BUY | BMRI | 2 Nov | HOLD (+0,27%) | 3 Nov @ 3.710 | 9 Nov @ 3.710 | −0,40% |
| 86 | Selalu BUY | BMRI | 9 Nov | BUY (+5,12%) | 10 Nov @ 3.720 | 16 Nov @ 3.900 | +4,42% |
| 87 | Selalu BUY | BMRI | 16 Nov | HOLD (−0,51%) | 17 Nov @ 3.900 | 23 Nov @ 3.880 | −0,91% |
| 88 | Selalu BUY | BBNI | 26 Okt | SELL (−5,19%) | 27 Okt @ 3.460 | 2 Nov @ 3.290 | −5,29% |
| 89 | Selalu BUY | BBNI | 2 Nov | BUY (+2,74%) | 3 Nov @ 3.320 | 9 Nov @ 3.380 | +1,40% |
| 90 | Selalu BUY | BBNI | 9 Nov | BUY (+6,51%) | 10 Nov @ 3.400 | 16 Nov @ 3.600 | +5,46% |
| 91 | Selalu BUY | BBNI | 16 Nov | HOLD (−1,67%) | 17 Nov @ 3.600 | 23 Nov @ 3.540 | −2,06% |

Dari 91 transaksi T+5, 41 berasal dari sinyal yang labelnya memang BUY. Return transaksi bisa berbeda dari return label karena beli di harga buka T+1 (bukan harga tutup T) dan sudah dipotong biaya.

#### Simulasi 1, horizon T+1 (eksploratif)

**Nilai akhir Rp1.000.000 per strategi per bank, horizon T+1**

| Strategi | BBCA | BBRI | BMRI | BBNI | Gabungan 4 bank (modal Rp4 juta) |
|---|---:|---:|---:|---:|---:|
| Claude A (agen + berita) | Rp1.123.258 (+12,33%) | Rp964.212 (−3,58%) | Rp1.003.292 (+0,33%) | Rp935.985 (−6,40%) | Rp4.026.746 (+0,67%) |
| DeepSeek A (agen + berita) | Rp1.080.638 (+8,06%) | Rp985.939 (−1,41%) | Rp1.012.852 (+1,29%) | Rp989.216 (−1,08%) | Rp4.068.645 (+1,72%) |
| Claude B (agen tanpa berita) | Rp1.062.664 (+6,27%) | Rp995.648 (−0,44%) | Rp988.117 (−1,19%) | Rp978.068 (−2,19%) | Rp4.024.497 (+0,61%) |
| DeepSeek B (agen tanpa berita) | Rp1.039.498 (+3,95%) | Rp995.648 (−0,44%) | Rp981.770 (−1,82%) | Rp999.225 (−0,08%) | Rp4.016.141 (+0,40%) |
| Claude C (alur tetap) | Rp1.078.166 (+7,82%) | Rp999.054 (−0,09%) | Rp983.932 (−1,61%) | Rp990.732 (−0,93%) | Rp4.051.884 (+1,30%) |
| DeepSeek C (alur tetap) | Rp1.025.552 (+2,56%) | Rp1.028.318 (+2,83%) | Rp987.906 (−1,21%) | Rp943.687 (−5,63%) | Rp3.985.463 (−0,36%) |
| RSI | Rp1.070.321 (+7,03%) | Rp1.000.000 (tidak pernah beli) | Rp1.000.000 (tidak pernah beli) | Rp1.000.000 (tidak pernah beli) | Rp4.070.321 (+1,76%) |
| Momentum 5 hari | Rp1.027.496 (+2,75%) | Rp1.027.406 (+2,74%) | Rp962.786 (−3,72%) | Rp944.863 (−5,51%) | Rp3.962.551 (−0,94%) |
| Selalu BUY | Rp1.042.942 (+4,29%) | Rp962.543 (−3,75%) | Rp940.106 (−5,99%) | Rp898.725 (−10,13%) | Rp3.844.316 (−3,89%) |
| Selalu HOLD | Rp1.000.000 (tidak pernah beli) | Rp1.000.000 (tidak pernah beli) | Rp1.000.000 (tidak pernah beli) | Rp1.000.000 (tidak pernah beli) | Rp4.000.000 (0,00%) |

**Statistik transaksi, horizon T+1**

| Strategi | Transaksi | Untung | Rugi | BUY dipakai | BUY tidak dipakai: masih memegang | BUY tidak dipakai: lewat 27 Nov | Hari pegang (dari 96) | Total biaya | Nilai gabungan terendah |
|---|---:|---:|---:|---|---:|---:|---:|---:|---|
| Claude A (agen + berita) | 36 | 17 | 19 | 36 dari 36 | 0 | 0 | 36 (37,5%) | Rp143.326 | Rp3.934.631 (11 Nov) |
| DeepSeek A (agen + berita) | 30 | 15 | 15 | 30 dari 30 | 0 | 0 | 30 (31,2%) | Rp121.208 | Rp3.987.941 (27 Okt) |
| Claude B (agen tanpa berita) | 22 | 11 | 11 | 22 dari 22 | 0 | 0 | 22 (22,9%) | Rp88.411 | Rp3.983.275 (11 Nov) |
| DeepSeek B (agen tanpa berita) | 21 | 10 | 11 | 21 dari 21 | 0 | 0 | 21 (21,9%) | Rp84.394 | Rp3.987.941 (27 Okt) |
| Claude C (alur tetap) | 28 | 14 | 14 | 28 dari 28 | 0 | 0 | 28 (29,2%) | Rp112.581 | Rp3.988.699 (11 Nov) |
| DeepSeek C (alur tetap) | 43 | 21 | 22 | 43 dari 43 | 0 | 0 | 43 (44,8%) | Rp171.769 | Rp3.910.644 (30 Okt) |
| RSI | 3 | 2 | 1 | 3 dari 3 | 0 | 0 | 3 (3,1%) | Rp12.360 | Rp3.987.941 (27 Okt) |
| Momentum 5 hari | 48 | 22 | 26 | 48 dari 48 | 0 | 0 | 48 (50,0%) | Rp190.327 | Rp3.844.689 (29 Okt) |
| Selalu BUY | 92 | 43 | 49 | 92 dari 92 | 0 | 0 | 92 (95,8%) | Rp351.806 | Rp3.645.964 (3 Nov) |
| Selalu HOLD | 0 | 0 | 0 | 0 dari 0 | 0 | 0 | 0 (0,0%) | Rp0 | Rp4.000.000 (26 Okt) |

Hari pegang = jumlah hari bursa saat saham dipegang, dijumlah untuk empat bank (paling banyak 24 × 4 = 96).

Daftar semua transaksi horizon T+1 ada di [daftar transaksi paper trading](v1-sementara/hasil/daftar_transaksi_paper_trading.md).

#### Simulasi 1, horizon T+2 (eksploratif)

**Nilai akhir Rp1.000.000 per strategi per bank, horizon T+2**

| Strategi | BBCA | BBRI | BMRI | BBNI | Gabungan 4 bank (modal Rp4 juta) |
|---|---:|---:|---:|---:|---:|
| Claude A (agen + berita) | Rp1.109.765 (+10,98%) | Rp1.008.540 (+0,85%) | Rp1.008.764 (+0,88%) | Rp963.833 (−3,62%) | Rp4.090.902 (+2,27%) |
| DeepSeek A (agen + berita) | Rp1.213.738 (+21,37%) | Rp994.566 (−0,54%) | Rp1.025.079 (+2,51%) | Rp1.022.041 (+2,20%) | Rp4.255.425 (+6,39%) |
| Claude B (agen tanpa berita) | Rp1.029.649 (+2,96%) | Rp1.013.436 (+1,34%) | Rp994.552 (−0,54%) | Rp999.474 (−0,05%) | Rp4.037.111 (+0,93%) |
| DeepSeek B (agen tanpa berita) | Rp1.122.670 (+12,27%) | Rp1.013.436 (+1,34%) | Rp975.584 (−2,44%) | Rp985.418 (−1,46%) | Rp4.097.107 (+2,43%) |
| Claude C (alur tetap) | Rp1.082.074 (+8,21%) | Rp1.030.564 (+3,06%) | Rp993.126 (−0,69%) | Rp999.474 (−0,05%) | Rp4.105.238 (+2,63%) |
| DeepSeek C (alur tetap) | Rp1.096.033 (+9,60%) | Rp979.474 (−2,05%) | Rp1.002.455 (+0,25%) | Rp978.477 (−2,15%) | Rp4.056.438 (+1,41%) |
| RSI | Rp1.121.677 (+12,17%) | Rp1.000.000 (tidak pernah beli) | Rp1.000.000 (tidak pernah beli) | Rp1.000.000 (tidak pernah beli) | Rp4.121.677 (+3,04%) |
| Momentum 5 hari | Rp1.172.228 (+17,22%) | Rp1.025.900 (+2,59%) | Rp969.440 (−3,06%) | Rp979.248 (−2,08%) | Rp4.146.816 (+3,67%) |
| Selalu BUY | Rp1.139.378 (+13,94%) | Rp1.019.226 (+1,92%) | Rp981.106 (−1,89%) | Rp968.982 (−3,10%) | Rp4.108.692 (+2,72%) |
| Selalu HOLD | Rp1.000.000 (tidak pernah beli) | Rp1.000.000 (tidak pernah beli) | Rp1.000.000 (tidak pernah beli) | Rp1.000.000 (tidak pernah beli) | Rp4.000.000 (0,00%) |

**Statistik transaksi, horizon T+2**

| Strategi | Transaksi | Untung | Rugi | BUY dipakai | BUY tidak dipakai: masih memegang | BUY tidak dipakai: lewat 27 Nov | Hari pegang (dari 96) | Total biaya | Nilai gabungan terendah |
|---|---:|---:|---:|---|---:|---:|---:|---:|---|
| Claude A (agen + berita) | 21 | 10 | 11 | 21 dari 36 | 14 | 1 | 42 (43,8%) | Rp84.763 | Rp3.938.840 (5 Nov) |
| DeepSeek A (agen + berita) | 19 | 11 | 8 | 19 dari 30 | 10 | 1 | 38 (39,6%) | Rp80.588 | Rp3.987.941 (27 Okt) |
| Claude B (agen tanpa berita) | 14 | 8 | 6 | 14 dari 22 | 8 | 0 | 28 (29,2%) | Rp56.470 | Rp3.987.218 (11 Nov) |
| DeepSeek B (agen tanpa berita) | 15 | 7 | 8 | 15 dari 21 | 5 | 1 | 30 (31,2%) | Rp61.637 | Rp3.987.941 (27 Okt) |
| Claude C (alur tetap) | 18 | 10 | 8 | 18 dari 28 | 10 | 0 | 36 (37,5%) | Rp72.971 | Rp4.000.000 (26 Okt) |
| DeepSeek C (alur tetap) | 25 | 14 | 11 | 25 dari 43 | 16 | 2 | 50 (52,1%) | Rp100.890 | Rp3.877.120 (3 Nov) |
| RSI | 2 | 2 | 0 | 2 dari 3 | 1 | 0 | 4 (4,2%) | Rp8.567 | Rp3.987.941 (27 Okt) |
| Momentum 5 hari | 29 | 15 | 14 | 29 dari 48 | 17 | 2 | 58 (60,4%) | Rp119.035 | Rp3.903.196 (29 Okt) |
| Selalu BUY | 48 | 26 | 22 | 48 dari 92 | 40 | 4 | 96 (100,0%) | Rp191.134 | Rp3.686.345 (3 Nov) |
| Selalu HOLD | 0 | 0 | 0 | 0 dari 0 | 0 | 0 | 0 (0,0%) | Rp0 | Rp4.000.000 (26 Okt) |

Hari pegang = jumlah hari bursa saat saham dipegang, dijumlah untuk empat bank (paling banyak 24 × 4 = 96).

Daftar semua transaksi horizon T+2 ada di [daftar transaksi paper trading](v1-sementara/hasil/daftar_transaksi_paper_trading.md).

#### Simulasi 1, horizon T+3 (eksploratif)

**Nilai akhir Rp1.000.000 per strategi per bank, horizon T+3**

| Strategi | BBCA | BBRI | BMRI | BBNI | Gabungan 4 bank (modal Rp4 juta) |
|---|---:|---:|---:|---:|---:|
| Claude A (agen + berita) | Rp1.125.636 (+12,56%) | Rp1.022.149 (+2,21%) | Rp1.006.388 (+0,64%) | Rp966.395 (−3,36%) | Rp4.120.568 (+3,01%) |
| DeepSeek A (agen + berita) | Rp1.142.325 (+14,23%) | Rp1.004.413 (+0,44%) | Rp1.065.605 (+6,56%) | Rp1.050.043 (+5,00%) | Rp4.262.386 (+6,56%) |
| Claude B (agen tanpa berita) | Rp1.033.945 (+3,39%) | Rp1.004.413 (+0,44%) | Rp1.020.139 (+2,01%) | Rp1.036.153 (+3,62%) | Rp4.094.649 (+2,37%) |
| DeepSeek B (agen tanpa berita) | Rp1.109.811 (+10,98%) | Rp1.004.413 (+0,44%) | Rp1.021.377 (+2,14%) | Rp1.015.429 (+1,54%) | Rp4.151.029 (+3,78%) |
| Claude C (alur tetap) | Rp1.071.785 (+7,18%) | Rp982.912 (−1,71%) | Rp1.021.377 (+2,14%) | Rp1.036.153 (+3,62%) | Rp4.112.226 (+2,81%) |
| DeepSeek C (alur tetap) | Rp1.155.761 (+15,58%) | Rp985.524 (−1,45%) | Rp1.063.787 (+6,38%) | Rp979.350 (−2,06%) | Rp4.184.422 (+4,61%) |
| RSI | Rp1.065.815 (+6,58%) | Rp1.000.000 (tidak pernah beli) | Rp1.000.000 (tidak pernah beli) | Rp1.000.000 (tidak pernah beli) | Rp4.065.815 (+1,65%) |
| Momentum 5 hari | Rp1.139.937 (+13,99%) | Rp1.041.554 (+4,16%) | Rp971.154 (−2,88%) | Rp987.611 (−1,24%) | Rp4.140.255 (+3,51%) |
| Selalu BUY | Rp1.123.830 (+12,38%) | Rp1.043.530 (+4,35%) | Rp1.010.662 (+1,07%) | Rp1.006.082 (+0,61%) | Rp4.184.104 (+4,60%) |
| Selalu HOLD | Rp1.000.000 (tidak pernah beli) | Rp1.000.000 (tidak pernah beli) | Rp1.000.000 (tidak pernah beli) | Rp1.000.000 (tidak pernah beli) | Rp4.000.000 (0,00%) |

**Statistik transaksi, horizon T+3**

| Strategi | Transaksi | Untung | Rugi | BUY dipakai | BUY tidak dipakai: masih memegang | BUY tidak dipakai: lewat 27 Nov | Hari pegang (dari 96) | Total biaya | Nilai gabungan terendah |
|---|---:|---:|---:|---|---:|---:|---:|---:|---|
| Claude A (agen + berita) | 18 | 12 | 6 | 18 dari 36 | 17 | 1 | 54 (56,2%) | Rp72.760 | Rp3.876.370 (5 Nov) |
| DeepSeek A (agen + berita) | 17 | 10 | 7 | 17 dari 30 | 12 | 1 | 51 (53,1%) | Rp71.213 | Rp3.987.941 (27 Okt) |
| Claude B (agen tanpa berita) | 11 | 6 | 5 | 11 dari 22 | 11 | 0 | 33 (34,4%) | Rp44.991 | Rp3.987.218 (11 Nov) |
| DeepSeek B (agen tanpa berita) | 12 | 6 | 6 | 12 dari 21 | 8 | 1 | 36 (37,5%) | Rp48.950 | Rp3.987.941 (27 Okt) |
| Claude C (alur tetap) | 15 | 9 | 6 | 15 dari 28 | 13 | 0 | 45 (46,9%) | Rp60.832 | Rp3.961.817 (11 Nov) |
| DeepSeek C (alur tetap) | 20 | 12 | 8 | 20 dari 43 | 21 | 2 | 60 (62,5%) | Rp81.485 | Rp3.854.633 (3 Nov) |
| RSI | 2 | 1 | 1 | 2 dari 3 | 1 | 0 | 6 (6,2%) | Rp8.157 | Rp3.987.941 (27 Okt) |
| Momentum 5 hari | 19 | 11 | 8 | 19 dari 48 | 26 | 3 | 57 (59,4%) | Rp77.270 | Rp3.862.209 (29 Okt) |
| Selalu BUY | 28 | 15 | 13 | 28 dari 92 | 56 | 8 | 84 (87,5%) | Rp112.089 | Rp3.740.846 (3 Nov) |
| Selalu HOLD | 0 | 0 | 0 | 0 dari 0 | 0 | 0 | 0 (0,0%) | Rp0 | Rp4.000.000 (26 Okt) |

Hari pegang = jumlah hari bursa saat saham dipegang, dijumlah untuk empat bank (paling banyak 24 × 4 = 96).

Daftar semua transaksi horizon T+3 ada di [daftar transaksi paper trading](v1-sementara/hasil/daftar_transaksi_paper_trading.md).

#### Simulasi 1, horizon T+4 (eksploratif)

**Nilai akhir Rp1.000.000 per strategi per bank, horizon T+4**

| Strategi | BBCA | BBRI | BMRI | BBNI | Gabungan 4 bank (modal Rp4 juta) |
|---|---:|---:|---:|---:|---:|
| Claude A (agen + berita) | Rp1.099.974 (+10,00%) | Rp1.016.187 (+1,62%) | Rp980.074 (−1,99%) | Rp997.077 (−0,29%) | Rp4.093.312 (+2,33%) |
| DeepSeek A (agen + berita) | Rp1.243.034 (+24,30%) | Rp998.555 (−0,14%) | Rp1.078.179 (+7,82%) | Rp1.009.304 (+0,93%) | Rp4.329.072 (+8,23%) |
| Claude B (agen tanpa berita) | Rp1.038.353 (+3,84%) | Rp1.014.946 (+1,49%) | Rp993.452 (−0,65%) | Rp1.043.289 (+4,33%) | Rp4.090.040 (+2,25%) |
| DeepSeek B (agen tanpa berita) | Rp1.125.766 (+12,58%) | Rp1.014.946 (+1,49%) | Rp1.027.947 (+2,79%) | Rp1.009.304 (+0,93%) | Rp4.177.964 (+4,45%) |
| Claude C (alur tetap) | Rp1.129.751 (+12,98%) | Rp989.685 (−1,03%) | Rp1.027.947 (+2,79%) | Rp1.043.289 (+4,33%) | Rp4.190.672 (+4,77%) |
| DeepSeek C (alur tetap) | Rp1.199.839 (+19,98%) | Rp1.010.295 (+1,03%) | Rp1.065.161 (+6,52%) | Rp964.597 (−3,54%) | Rp4.239.892 (+6,00%) |
| RSI | Rp1.100.273 (+10,03%) | Rp1.000.000 (tidak pernah beli) | Rp1.000.000 (tidak pernah beli) | Rp1.000.000 (tidak pernah beli) | Rp4.100.273 (+2,51%) |
| Momentum 5 hari | Rp1.100.410 (+10,04%) | Rp1.045.403 (+4,54%) | Rp980.074 (−1,99%) | Rp1.010.060 (+1,01%) | Rp4.135.948 (+3,40%) |
| Selalu BUY | Rp1.156.740 (+15,67%) | Rp1.041.230 (+4,12%) | Rp999.371 (−0,06%) | Rp1.004.355 (+0,44%) | Rp4.201.695 (+5,04%) |
| Selalu HOLD | Rp1.000.000 (tidak pernah beli) | Rp1.000.000 (tidak pernah beli) | Rp1.000.000 (tidak pernah beli) | Rp1.000.000 (tidak pernah beli) | Rp4.000.000 (0,00%) |

**Statistik transaksi, horizon T+4**

| Strategi | Transaksi | Untung | Rugi | BUY dipakai | BUY tidak dipakai: masih memegang | BUY tidak dipakai: lewat 27 Nov | Hari pegang (dari 96) | Total biaya | Nilai gabungan terendah |
|---|---:|---:|---:|---|---:|---:|---:|---:|---|
| Claude A (agen + berita) | 13 | 7 | 6 | 13 dari 36 | 22 | 1 | 52 (54,2%) | Rp52.500 | Rp3.887.610 (29 Okt) |
| DeepSeek A (agen + berita) | 13 | 10 | 3 | 13 dari 30 | 16 | 1 | 52 (54,2%) | Rp54.960 | Rp3.987.941 (27 Okt) |
| Claude B (agen tanpa berita) | 8 | 5 | 3 | 8 dari 22 | 14 | 0 | 32 (33,3%) | Rp32.685 | Rp3.987.218 (11 Nov) |
| DeepSeek B (agen tanpa berita) | 10 | 8 | 2 | 10 dari 21 | 10 | 1 | 40 (41,7%) | Rp41.016 | Rp3.987.941 (27 Okt) |
| Claude C (alur tetap) | 11 | 8 | 3 | 11 dari 28 | 17 | 0 | 44 (45,8%) | Rp44.975 | Rp3.958.334 (11 Nov) |
| DeepSeek C (alur tetap) | 17 | 11 | 6 | 17 dari 43 | 23 | 3 | 68 (70,8%) | Rp69.904 | Rp3.882.431 (3 Nov) |
| RSI | 2 | 2 | 0 | 2 dari 3 | 1 | 0 | 8 (8,3%) | Rp8.276 | Rp3.987.941 (27 Okt) |
| Momentum 5 hari | 14 | 8 | 6 | 14 dari 48 | 30 | 4 | 56 (58,3%) | Rp56.800 | Rp3.862.209 (29 Okt) |
| Selalu BUY | 24 | 14 | 10 | 24 dari 92 | 56 | 12 | 96 (100,0%) | Rp96.927 | Rp3.715.768 (3 Nov) |
| Selalu HOLD | 0 | 0 | 0 | 0 dari 0 | 0 | 0 | 0 (0,0%) | Rp0 | Rp4.000.000 (26 Okt) |

Hari pegang = jumlah hari bursa saat saham dipegang, dijumlah untuk empat bank (paling banyak 24 × 4 = 96).

Daftar semua transaksi horizon T+4 ada di [daftar transaksi paper trading](v1-sementara/hasil/daftar_transaksi_paper_trading.md).

#### Contoh hitungan satu transaksi simulasi 1

DeepSeek A (agen + berita), BBCA, horizon T+5, transaksi pertama: sinyal BUY tanggal 26 Okt, beli 27 Okt di harga buka 4.940, jual 2 Nov (T+5) di harga tutup 4.980.

| Langkah | Hitungan | Hasil |
|---|---|---:|
| Faktor transaksi | (4.980 × 0,9975) / (4.940 × 1,0015) | 1,004071 |
| Nilai setelah transaksi | Rp1.000.000 × 1,004071 | Rp1.004.071 (+0,41%) |

Nilai akhir per bank = Rp1.000.000 × hasil kali faktor semua transaksi di bank itu. Setiap nilai akhir sudah dihitung tiga cara (simulasi harian dan daftar transaksi di skrip 07, lalu hitung ulang di skrip 10) dan hasilnya sama.

### 11.3 Simulasi 2: ikut sinyal (beli saat BUY, jual saat SELL)

#### Aturan simulasi 2

- BUY = beli kalau belum memegang saham. SELL = jual kalau sedang memegang. HOLD, jawaban tidak valid, dan hari tanpa sinyal = tidak ada tindakan, jadi saham terus dipegang sampai ada SELL.
- Beli dan jual dieksekusi di harga buka hari bursa berikutnya. Posisi yang masih ada dijual di harga tutup 27 November 2026.
- **Selalu BUY di simulasi ini sama dengan buy & hold**: satu kali beli pada 27 Okt, dijual 27 Nov.
- Nilai harian dihitung seolah semua saham dijual di harga tutup hari itu (sudah dipotong biaya jual).

#### Hasil Rp1 juta per strategi per bank (simulasi 2)

| Strategi | BBCA | BBRI | BMRI | BBNI | Gabungan 4 bank (modal Rp4 juta) |
|---|---:|---:|---:|---:|---:|
| Claude A (agen + berita) | Rp1.138.997 (+13,90%) | Rp1.118.702 (+11,87%) | Rp1.014.359 (+1,44%) | Rp1.039.185 (+3,92%) | Rp4.311.244 (+7,78%) |
| DeepSeek A (agen + berita) | Rp1.219.829 (+21,98%) | Rp1.022.303 (+2,23%) | Rp1.096.163 (+9,62%) | Rp1.085.476 (+8,55%) | Rp4.423.772 (+10,59%) |
| Claude B (agen tanpa berita) | Rp1.122.260 (+12,23%) | Rp1.005.867 (+0,59%) | Rp1.006.221 (+0,62%) | Rp1.057.524 (+5,75%) | Rp4.191.873 (+4,80%) |
| DeepSeek B (agen tanpa berita) | Rp1.242.052 (+24,21%) | Rp1.022.303 (+2,23%) | Rp1.008.808 (+0,88%) | Rp1.088.517 (+8,85%) | Rp4.361.681 (+9,04%) |
| Claude C (alur tetap) | Rp1.122.260 (+12,23%) | Rp1.079.587 (+7,96%) | Rp1.029.292 (+2,93%) | Rp1.057.524 (+5,75%) | Rp4.288.663 (+7,22%) |
| DeepSeek C (alur tetap) | Rp1.146.509 (+14,65%) | Rp1.079.587 (+7,96%) | Rp1.054.910 (+5,49%) | Rp1.040.301 (+4,03%) | Rp4.321.306 (+8,03%) |
| RSI | Rp1.124.035 (+12,40%) | Rp1.000.000 (tidak pernah beli) | Rp1.000.000 (tidak pernah beli) | Rp1.000.000 (tidak pernah beli) | Rp4.124.035 (+3,10%) |
| Momentum 5 hari | Rp1.179.715 (+17,97%) | Rp1.056.411 (+5,64%) | Rp1.014.155 (+1,42%) | Rp1.022.451 (+2,25%) | Rp4.272.732 (+6,82%) |
| Selalu BUY | Rp1.209.724 (+20,97%) | Rp1.079.587 (+7,96%) | Rp1.031.944 (+3,19%) | Rp1.039.185 (+3,92%) | Rp4.360.441 (+9,01%) |
| Selalu HOLD | Rp1.000.000 (tidak pernah beli) | Rp1.000.000 (tidak pernah beli) | Rp1.000.000 (tidak pernah beli) | Rp1.000.000 (tidak pernah beli) | Rp4.000.000 (0,00%) |

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="v1-sementara/hasil/grafik/paper_trading_per_bank_gelap.svg">
  <img alt="Empat panel grafik garis nilai harian Rp1 juta per strategi di BBCA, BBRI, BMRI, dan BBNI" src="v1-sementara/hasil/grafik/paper_trading_per_bank_terang.svg" width="100%">
</picture>

**Dibandingkan selalu BUY (buy & hold) di bank yang sama**

| Strategi | BBCA | BBRI | BMRI | BBNI | Gabungan |
|---|---|---|---|---|---|
| Claude A (agen + berita) | kalah −7,07% | unggul +3,91% | kalah −1,75% | sama | kalah −1,23% |
| DeepSeek A (agen + berita) | unggul +1,01% | kalah −5,73% | unggul +6,43% | unggul +4,63% | unggul +1,58% |
| Claude B (agen tanpa berita) | kalah −8,74% | kalah −7,37% | kalah −2,57% | unggul +1,83% | kalah −4,21% |
| DeepSeek B (agen tanpa berita) | unggul +3,24% | kalah −5,73% | kalah −2,31% | unggul +4,93% | unggul +0,03% |
| Claude C (alur tetap) | kalah −8,74% | sama | kalah −0,26% | unggul +1,83% | kalah −1,79% |
| DeepSeek C (alur tetap) | kalah −6,32% | sama | unggul +2,30% | unggul +0,11% | kalah −0,98% |
| RSI | kalah −8,57% | kalah −7,96% | kalah −3,19% | kalah −3,92% | kalah −5,91% |
| Momentum 5 hari | kalah −3,00% | kalah −2,32% | kalah −1,77% | kalah −1,67% | kalah −2,19% |
| Selalu HOLD | kalah −20,97% | kalah −7,96% | kalah −3,19% | kalah −3,92% | kalah −9,01% |

Selisih dalam poin persen return terhadap buy & hold di bank yang sama. Pada gabungan empat bank, hanya 2 dari 8 strategi aktif yang melampaui buy & hold: DeepSeek A (agen + berita) dan DeepSeek B (agen tanpa berita).

#### Gabungan empat bank (simulasi 2)

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="v1-sementara/hasil/grafik/paper_trading_gabungan_gelap.svg">
  <img alt="Grafik garis nilai harian gabungan empat bank, modal Rp4 juta, untuk lima strategi" src="v1-sementara/hasil/grafik/paper_trading_gabungan_terang.svg" width="100%">
</picture>

| Strategi | Nilai akhir | Return | Transaksi | Untung | Rugi | Waktu memegang saham | Total biaya |
|---|---:|---:|---:|---:|---:|---:|---:|
| DeepSeek A (agen + berita) | Rp4.423.772 | +10,59% | 6 | 5 | 1 | 56,2% | Rp25.361 |
| DeepSeek B (agen tanpa berita) | Rp4.361.681 | +9,04% | 6 | 6 | 0 | 41,7% | Rp25.521 |
| Selalu BUY | Rp4.360.441 | +9,01% | 4 | 4 | 0 | 100,0% | Rp16.919 |
| DeepSeek C (alur tetap) | Rp4.321.306 | +8,03% | 8 | 6 | 2 | 74,0% | Rp32.842 |
| Claude A (agen + berita) | Rp4.311.244 | +7,78% | 5 | 4 | 1 | 71,9% | Rp20.620 |
| Claude C (alur tetap) | Rp4.288.663 | +7,22% | 4 | 4 | 0 | 65,6% | Rp16.740 |
| Momentum 5 hari | Rp4.272.732 | +6,82% | 8 | 4 | 4 | 70,8% | Rp32.135 |
| Claude B (agen tanpa berita) | Rp4.191.873 | +4,80% | 4 | 4 | 0 | 41,7% | Rp16.497 |
| RSI | Rp4.124.035 | +3,10% | 1 | 1 | 0 | 15,6% | Rp4.315 |
| Selalu HOLD | Rp4.000.000 | 0,00% | 0 | 0 | 0 | 0,0% | Rp0 |

Satu transaksi = satu kali beli lalu jual. Waktu memegang saham = persentase hari bursa yang ditutup dengan memegang saham, dirata-rata untuk empat bank. Persentase return gabungan sama dengan rata-rata return keempat bank, karena modal setiap bank sama.

#### Fase rugi selama periode (simulasi 2)

| Strategi | Nilai gabungan terendah | Tanggal | Hari di bawah modal | Transaksi rugi |
|---|---:|---|---:|---|
| Claude A (agen + berita) | Rp3.867.459 (−3,31%) | 4 Nov | 11 | 1 dari 5 |
| DeepSeek A (agen + berita) | Rp3.987.941 (−0,30%) | 27 Okt | 5 | 1 dari 6 |
| Claude B (agen tanpa berita) | Rp3.987.218 (−0,32%) | 11 Nov | 2 | 0 dari 4 |
| DeepSeek B (agen tanpa berita) | Rp3.987.941 (−0,30%) | 27 Okt | 1 | 0 dari 6 |
| Claude C (alur tetap) | Rp3.926.355 (−1,84%) | 3 Nov | 10 | 0 dari 4 |
| DeepSeek C (alur tetap) | Rp3.870.002 (−3,25%) | 3 Nov | 11 | 2 dari 8 |
| RSI | Rp3.975.844 (−0,60%) | 3 Nov | 4 | 0 dari 1 |
| Momentum 5 hari | Rp3.855.006 (−3,62%) | 30 Okt | 12 | 4 dari 8 |
| Selalu BUY | Rp3.744.923 (−6,38%) | 3 Nov | 10 | 0 dari 4 |
| Selalu HOLD | Rp4.000.000 (0,00%) | 26 Okt | 0 | 0 dari 0 |

Transaksi yang rugi:

| Strategi | Bank | Beli (harga buka) | Jual | Return | Nilai akhir dari Rp1 juta |
|---|---|---|---|---:|---:|
| Claude A (agen + berita) | BMRI | 27 Okt @ 3.880 | 2 Nov @ 3.720 | −4,51% | Rp954.934 |
| DeepSeek A (agen + berita) | BBCA | 27 Okt @ 4.940 | 30 Okt @ 4.900 | −1,21% | Rp987.941 |
| DeepSeek C (alur tetap) | BBCA | 27 Okt @ 4.940 | 30 Okt @ 4.900 | −1,21% | Rp987.941 |
| DeepSeek C (alur tetap) | BBNI | 27 Okt @ 3.460 | 3 Nov @ 3.320 | −4,43% | Rp955.705 |
| Momentum 5 hari | BBCA | 27 Okt @ 4.940 | 28 Okt @ 4.920 | −0,80% | Rp991.974 |
| Momentum 5 hari | BBRI | 27 Okt @ 2.860 | 30 Okt @ 2.800 | −2,49% | Rp975.111 |
| Momentum 5 hari | BMRI | 27 Okt @ 3.880 | 30 Okt @ 3.710 | −4,76% | Rp952.367 |
| Momentum 5 hari | BBNI | 27 Okt @ 3.460 | 30 Okt @ 3.250 | −6,44% | Rp935.555 |

Pada 3 November, saat harga keempat bank berada di sekitar titik terendahnya, nilai gabungan 7 dari 9 strategi yang pernah membeli saham berada di bawah modal Rp4.000.000: Claude A (agen + berita), DeepSeek A (agen + berita), Claude C (alur tetap), DeepSeek C (alur tetap), RSI, Momentum 5 hari, dan Selalu BUY.

#### Varian aturan: HOLD diartikan jual dan keluar (simulasi 2)

| Strategi | Nilai akhir gabungan | Return | Return aturan utama |
|---|---:|---:|---:|
| Claude A (agen + berita) | Rp4.135.369 | +3,38% | +7,78% |
| DeepSeek A (agen + berita) | Rp4.216.231 | +5,41% | +10,59% |
| Claude B (agen tanpa berita) | Rp4.075.127 | +1,88% | +4,80% |
| DeepSeek B (agen tanpa berita) | Rp4.076.562 | +1,91% | +9,04% |
| Claude C (alur tetap) | Rp4.157.032 | +3,93% | +7,22% |
| DeepSeek C (alur tetap) | Rp4.168.937 | +4,22% | +8,03% |
| RSI | Rp4.105.262 | +2,63% | +3,10% |
| Momentum 5 hari | Rp4.109.540 | +2,74% | +6,82% |
| Selalu BUY | Rp4.360.441 | +9,01% | +9,01% |
| Selalu HOLD | Rp4.000.000 | 0,00% | 0,00% |

Dengan aturan ini, semua strategi lain berada di bawah selalu BUY (buy & hold). Hasil simulasi sangat bergantung pada arti satu label.

#### Daftar semua transaksi (simulasi 2)

| No | Strategi | Bank | Beli (tanggal @ harga buka) | Jual (tanggal @ harga) | Faktor | Return | Nilai akhir dari Rp1 juta |
|---:|---|---|---|---|---:|---:|---:|
| 1 | Claude A (agen + berita) | BBCA | 5 Nov @ 5.050 | 24 Nov @ 5.775 | 1,1390 | +13,90% | Rp1.138.997 |
| 2 | Claude A (agen + berita) | BBRI | 5 Nov @ 2.760 | 27 Nov (tutup) @ 3.100 | 1,1187 | +11,87% | Rp1.118.702 |
| 3 | Claude A (agen + berita) | BMRI | 27 Okt @ 3.880 | 2 Nov @ 3.720 | 0,9549 | −4,51% | Rp954.934 |
| 4 | Claude A (agen + berita) | BMRI | 11 Nov @ 3.760 | 26 Nov @ 4.010 | 1,0622 | +6,22% | Rp1.062.230 |
| 5 | Claude A (agen + berita) | BBNI | 27 Okt @ 3.460 | 27 Nov (tutup) @ 3.610 | 1,0392 | +3,92% | Rp1.039.185 |
| 6 | DeepSeek A (agen + berita) | BBCA | 27 Okt @ 4.940 | 30 Okt @ 4.900 | 0,9879 | −1,21% | Rp987.941 |
| 7 | DeepSeek A (agen + berita) | BBCA | 4 Nov @ 4.840 | 27 Nov (tutup) @ 6.000 | 1,2347 | +23,47% | Rp1.234.718 |
| 8 | DeepSeek A (agen + berita) | BBRI | 13 Nov @ 3.030 | 24 Nov @ 3.110 | 1,0223 | +2,23% | Rp1.022.303 |
| 9 | DeepSeek A (agen + berita) | BMRI | 6 Nov @ 3.580 | 24 Nov @ 3.940 | 1,0962 | +9,62% | Rp1.096.163 |
| 10 | DeepSeek A (agen + berita) | BBNI | 6 Nov @ 3.290 | 25 Nov @ 3.570 | 1,0808 | +8,08% | Rp1.080.772 |
| 11 | DeepSeek A (agen + berita) | BBNI | 27 Nov @ 3.580 | 27 Nov (tutup) @ 3.610 | 1,0044 | +0,44% | Rp1.004.352 |
| 12 | Claude B (agen tanpa berita) | BBCA | 12 Nov @ 5.325 | 27 Nov (tutup) @ 6.000 | 1,1223 | +12,23% | Rp1.122.260 |
| 13 | Claude B (agen tanpa berita) | BBRI | 13 Nov @ 3.030 | 26 Nov @ 3.060 | 1,0059 | +0,59% | Rp1.005.867 |
| 14 | Claude B (agen tanpa berita) | BMRI | 17 Nov @ 3.900 | 24 Nov @ 3.940 | 1,0062 | +0,62% | Rp1.006.221 |
| 15 | Claude B (agen tanpa berita) | BBNI | 10 Nov @ 3.400 | 27 Nov (tutup) @ 3.610 | 1,0575 | +5,75% | Rp1.057.524 |
| 16 | DeepSeek B (agen tanpa berita) | BBCA | 27 Okt @ 4.940 | 29 Okt @ 5.275 | 1,0635 | +6,35% | Rp1.063.549 |
| 17 | DeepSeek B (agen tanpa berita) | BBCA | 4 Nov @ 4.840 | 19 Nov @ 5.675 | 1,1678 | +16,78% | Rp1.167.838 |
| 18 | DeepSeek B (agen tanpa berita) | BBRI | 13 Nov @ 3.030 | 24 Nov @ 3.110 | 1,0223 | +2,23% | Rp1.022.303 |
| 19 | DeepSeek B (agen tanpa berita) | BMRI | 13 Nov @ 3.890 | 24 Nov @ 3.940 | 1,0088 | +0,88% | Rp1.008.808 |
| 20 | DeepSeek B (agen tanpa berita) | BBNI | 6 Nov @ 3.290 | 24 Nov @ 3.580 | 1,0838 | +8,38% | Rp1.083.800 |
| 21 | DeepSeek B (agen tanpa berita) | BBNI | 27 Nov @ 3.580 | 27 Nov (tutup) @ 3.610 | 1,0044 | +0,44% | Rp1.004.352 |
| 22 | Claude C (alur tetap) | BBCA | 10 Nov @ 5.325 | 27 Nov (tutup) @ 6.000 | 1,1223 | +12,23% | Rp1.122.260 |
| 23 | Claude C (alur tetap) | BBRI | 27 Okt @ 2.860 | 27 Nov (tutup) @ 3.100 | 1,0796 | +7,96% | Rp1.079.587 |
| 24 | Claude C (alur tetap) | BMRI | 13 Nov @ 3.890 | 27 Nov (tutup) @ 4.020 | 1,0293 | +2,93% | Rp1.029.292 |
| 25 | Claude C (alur tetap) | BBNI | 10 Nov @ 3.400 | 27 Nov (tutup) @ 3.610 | 1,0575 | +5,75% | Rp1.057.524 |
| 26 | DeepSeek C (alur tetap) | BBCA | 27 Okt @ 4.940 | 30 Okt @ 4.900 | 0,9879 | −1,21% | Rp987.941 |
| 27 | DeepSeek C (alur tetap) | BBCA | 4 Nov @ 4.840 | 6 Nov @ 5.025 | 1,0341 | +3,41% | Rp1.034.076 |
| 28 | DeepSeek C (alur tetap) | BBCA | 10 Nov @ 5.325 | 27 Nov (tutup) @ 6.000 | 1,1223 | +12,23% | Rp1.122.260 |
| 29 | DeepSeek C (alur tetap) | BBRI | 27 Okt @ 2.860 | 27 Nov (tutup) @ 3.100 | 1,0796 | +7,96% | Rp1.079.587 |
| 30 | DeepSeek C (alur tetap) | BMRI | 10 Nov @ 3.720 | 24 Nov @ 3.940 | 1,0549 | +5,49% | Rp1.054.910 |
| 31 | DeepSeek C (alur tetap) | BBNI | 27 Okt @ 3.460 | 3 Nov @ 3.320 | 0,9557 | −4,43% | Rp955.705 |
| 32 | DeepSeek C (alur tetap) | BBNI | 6 Nov @ 3.290 | 24 Nov @ 3.580 | 1,0838 | +8,38% | Rp1.083.800 |
| 33 | DeepSeek C (alur tetap) | BBNI | 27 Nov @ 3.580 | 27 Nov (tutup) @ 3.610 | 1,0044 | +0,44% | Rp1.004.352 |
| 34 | RSI | BBCA | 27 Okt @ 4.940 | 17 Nov @ 5.575 | 1,1240 | +12,40% | Rp1.124.035 |
| 35 | Momentum 5 hari | BBCA | 27 Okt @ 4.940 | 28 Okt @ 4.920 | 0,9920 | −0,80% | Rp991.974 |
| 36 | Momentum 5 hari | BBCA | 6 Nov @ 5.025 | 27 Nov (tutup) @ 6.000 | 1,1893 | +18,93% | Rp1.189.261 |
| 37 | Momentum 5 hari | BBRI | 27 Okt @ 2.860 | 30 Okt @ 2.800 | 0,9751 | −2,49% | Rp975.111 |
| 38 | Momentum 5 hari | BBRI | 11 Nov @ 2.850 | 27 Nov (tutup) @ 3.100 | 1,0834 | +8,34% | Rp1.083.375 |
| 39 | Momentum 5 hari | BMRI | 27 Okt @ 3.880 | 30 Okt @ 3.710 | 0,9524 | −4,76% | Rp952.367 |
| 40 | Momentum 5 hari | BMRI | 11 Nov @ 3.760 | 27 Nov (tutup) @ 4.020 | 1,0649 | +6,49% | Rp1.064.879 |
| 41 | Momentum 5 hari | BBNI | 27 Okt @ 3.460 | 30 Okt @ 3.250 | 0,9356 | −6,44% | Rp935.555 |
| 42 | Momentum 5 hari | BBNI | 6 Nov @ 3.290 | 27 Nov (tutup) @ 3.610 | 1,0929 | +9,29% | Rp1.092.882 |
| 43 | Selalu BUY | BBCA | 27 Okt @ 4.940 | 27 Nov (tutup) @ 6.000 | 1,2097 | +20,97% | Rp1.209.724 |
| 44 | Selalu BUY | BBRI | 27 Okt @ 2.860 | 27 Nov (tutup) @ 3.100 | 1,0796 | +7,96% | Rp1.079.587 |
| 45 | Selalu BUY | BMRI | 27 Okt @ 3.880 | 27 Nov (tutup) @ 4.020 | 1,0319 | +3,19% | Rp1.031.944 |
| 46 | Selalu BUY | BBNI | 27 Okt @ 3.460 | 27 Nov (tutup) @ 3.610 | 1,0392 | +3,92% | Rp1.039.185 |

Jual dengan tanda (tutup) memakai harga tutup 27 Nov; jual lainnya memakai harga buka. Nilai akhir per bank adalah hasil kali faktor semua transaksi di bank itu dikali Rp1.000.000.

#### Contoh hitungan manual: DeepSeek A (agen + berita), BBCA, modal Rp1.000.000 (simulasi 2)

| Langkah | Hitungan | Hasil |
|---|---|---:|
| Beli 27 Okt @ 4.940, jual 30 Okt @ 4.900 | (4.900 × 0,9975) / (4.940 × 1,0015) | 0,987941 |
| Beli 4 Nov @ 4.840, jual 27 Nov (tutup) @ 6.000 | (6.000 × 0,9975) / (4.840 × 1,0015) | 1,234718 |
| Nilai akhir | Rp1.000.000 × 0,987941 × 1,234718 = Rp1.000.000 × 1,219829 | Rp1.219.829 (+21,98%) |

### 11.4 Pergerakan harga empat bank

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="v1-sementara/hasil/grafik/pergerakan_harga_gelap.svg">
  <img alt="Grafik garis perubahan harga tutup BBCA, BBRI, BMRI, dan BBNI dari 26 Oktober sampai 27 November 2026" src="v1-sementara/hasil/grafik/pergerakan_harga_terang.svg" width="100%">
</picture>

| Tanggal | BBCA | BBRI | BMRI | BBNI |
|---|---:|---:|---:|---:|
| 26 Okt | 0,00% | 0,00% | 0,00% | 0,00% |
| 27 Okt | −0,81% | −0,34% | −1,02% | −4,61% |
| 28 Okt | +6,78% | +0,34% | −1,79% | −3,46% |
| 29 Okt | 0,00% | −3,44% | −4,86% | −6,63% |
| 30 Okt | +0,81% | −3,78% | −4,86% | −4,32% |
| 2 Nov | +0,81% | −3,09% | −5,37% | −5,19% |
| 3 Nov | −2,02% | −8,59% | −8,18% | −7,78% |
| 4 Nov | −0,20% | −7,56% | −7,93% | −8,65% |
| 5 Nov | +3,74% | −6,87% | −7,67% | −4,32% |
| 6 Nov | +5,26% | −3,44% | −5,37% | −2,02% |
| 9 Nov | +7,79% | −3,09% | −5,12% | −2,59% |
| 10 Nov | +7,29% | −3,09% | −4,09% | −2,02% |
| 11 Nov | +7,79% | −1,72% | −3,58% | −2,88% |
| 12 Nov | +10,83% | +4,12% | −0,51% | 0,00% |
| 13 Nov | +11,34% | +5,15% | −0,51% | +1,73% |
| 16 Nov | +13,36% | +6,53% | −0,26% | +3,75% |
| 17 Nov | +11,34% | +6,53% | +0,77% | +4,90% |
| 18 Nov | +16,40% | +4,47% | +0,26% | +2,88% |
| 19 Nov | +14,37% | +6,19% | 0,00% | +3,17% |
| 20 Nov | +12,35% | +5,84% | −0,51% | +2,59% |
| 23 Nov | +14,88% | +5,50% | −0,77% | +2,02% |
| 24 Nov | +17,41% | +6,53% | +2,05% | +2,88% |
| 25 Nov | +17,91% | +5,50% | +2,30% | +3,17% |
| 26 Nov | +19,43% | +5,84% | +2,05% | +3,17% |
| 27 Nov | +21,46% | +6,53% | +2,81% | +4,03% |

Perubahan harga tutup dihitung dari harga tutup 26 Oktober 2026. Titik terendah: BBCA 3 Nov (−2,02%); BBRI 3 Nov (−8,59%); BMRI 3 Nov (−8,18%); BBNI 4 Nov (−8,65%). Sesudah itu keempatnya naik sampai 27 November: BBCA +21,46%; BBRI +6,53%; BMRI +2,81%; BBNI +4,03%.

### 11.5 Catatan simulasi

- Dengan Rp1 juta per bank, pembelian per lot (100 lembar) sebenarnya mungkin: harga satu lot paling mahal selama periode ini BBCA Rp593.389; BBRI Rp311.466; BMRI Rp401.602; BBNI Rp364.546. Tetapi akan ada sisa uang yang tidak terbelikan, jadi hasil nyata bisa sedikit berbeda dari simulasi saham pecahan.
- Periodenya hanya sekitar satu bulan dan pasar sedang naik kuat setelah awal November, jadi buy & hold sulit dikalahkan.
- Hasil dua simulasi bisa berbeda jauh untuk strategi yang sama. Contohnya DeepSeek A: +7,77% di simulasi 1 (T+5) dan +10,59% di simulasi 2. Jadi hasil paper trading sangat bergantung pada aturan yang dipilih.
- Hasil akhir juga bergantung pada tanggal simulasi dihentikan (lihat fase rugi di bagian 11.3).

## 12. Keterbatasan hasil sementara

- Data baru 76 dari paling banyak 116 kasus berlabel per model per kondisi, dan semuanya berasal dari satu periode pasar yang secara keseluruhan naik (keempat bank naik 2,8% sampai 21,5% selama 26 Okt – 27 Nov).
- Kasus pada hari berdekatan saling terkait karena jendela T+5-nya tumpang tindih; 19 hari bursa hanya setara sekitar empat jendela lima hari yang tidak tumpang tindih.
- Belum ada uji statistik dan interval kepercayaan, jadi selisih di halaman ini tidak boleh dibaca sebagai bermakna atau tidak bermakna.
- Data harga yang dipakai belum final; label resmi dihitung dari data harga final yang diambil setelah 11 Desember 2026.
- Hasil T+1 sampai T+4 eksploratif dan tidak dipakai untuk mengganti horizon utama.
- Penilaian juri LLM, validasi kappa, dan audit penyedia belum dilakukan.
- Hasil berlaku untuk prompt `live-prompt-v2`, satu versi tiap model, empat bank, dan satu periode pasar.
- Simulasi paper trading memakai aturan buatan dan saham pecahan; hasilnya tidak mewakili kinerja investasi nyata.

## 13. Bukti perhitungan

Semua angka di halaman ini berasal dari skrip di [`v1-sementara/skrip`](v1-sementara/skrip). Output setiap skrip disimpan apa adanya di [`v1-sementara/hasil/log`](v1-sementara/hasil/log). Log skrip 01 sampai 08 mencatat waktu jalan, commit repo utama, hash SHA-256 data input, dan hash SHA-256 file rumus. Skrip 09 dan 10 hanya membaca file CSV.

| Skrip | Isi | Log | SHA-256 log (16 karakter awal) |
|---|---|---|---|
| `01_kinerja.py` | Kinerja T+5 untuk RQ1, RQ2, dan bagian kinerja RQ3 | [01_kinerja.txt](v1-sementara/hasil/log/01_kinerja.txt) | `9fa50006cef50f12…` |
| `02_perilaku_tools.py` | Perilaku tools dan kesamaan A vs C (RQ3) | [02_perilaku_tools.txt](v1-sementara/hasil/log/02_perilaku_tools.txt) | `9b4bd71fea5e7f47…` |
| `03_konsistensi.py` | Konsistensi u1 vs u2 | [03_konsistensi.txt](v1-sementara/hasil/log/03_konsistensi.txt) | `e5fb287b0540ff3f…` |
| `04_ketahanan.py` | Kinerja lengkap per horizon T+1 s.d. T+5 dan uji kepekaan ambang | [04_ketahanan.txt](v1-sementara/hasil/log/04_ketahanan.txt) | `d2e74cb39c6f92b0…` |
| `05_klaim_numerik.py` | Klaim numerik (RQ4) | [05_klaim_numerik.txt](v1-sementara/hasil/log/05_klaim_numerik.txt) | `250cc10d2fcd263c…` |
| `06_token.py` | Jumlah token | [06_token.txt](v1-sementara/hasil/log/06_token.txt) | `ecab1eebd9e6dd14…` |
| `07_paper_trading.py` | Paper trading: simulasi 1 per horizon dan simulasi 2 ikut sinyal | [07_paper_trading.txt](v1-sementara/hasil/log/07_paper_trading.txt) | `2137de5742f6791a…` |
| `08_tabel_kasus.py` | Tabel per kasus | [08_tabel_kasus.txt](v1-sementara/hasil/log/08_tabel_kasus.txt) | `6ca75855bc576b2d…` |
| `09_grafik.py` | Grafik SVG dari file CSV | [09_grafik.txt](v1-sementara/hasil/log/09_grafik.txt) | `89c8cac98f7161a5…` |
| `10_readme.py` | Membuat halaman ini dan daftar transaksi dari file CSV | [10_readme.txt](v1-sementara/hasil/log/10_readme.txt) | – |

Ringkasan seluruh jalan beserta SHA-256 lengkap setiap log ada di [`00_ringkasan_jalan.txt`](v1-sementara/hasil/log/00_ringkasan_jalan.txt).

**Pengecekan otomatis yang harus lolos sebelum halaman ini dibuat**

- Metrik T+5 dari skrip 01 sama dengan metrik T+5 dari skrip 04 (dihitung terpisah).
- Semua metrik di halaman ini dihitung ulang dari `tabel_kasus.csv` dan sama dengan hasil skrip 01 dan 04.
- Nilai akhir paper trading sama bila dihitung dari simulasi harian, dari daftar transaksi, dan dihitung ulang di skrip 10.
- Kalimat kesimpulan di halaman ini disusun dari data atau dicek dengan assert.

**Hash yang bisa dicocokkan**

- Commit repo utama: `c12192430a39400e07ce8e53548de480ea0f7f37`.
- Hash SHA-256 gabungan data input (722 file, hanya dibaca): `9e3a3083613cada20e5893e7cadeb43e0d8fae400f6a927dc8199b552878cdad`.
- File rumus di [`v1-sementara/rumus/evaluasi`](v1-sementara/rumus/evaluasi) adalah salinan persis dari repo utama. Hash SHA-256 ketiganya sama dengan hash yang tercatat di praregistrasi 26 Oktober 2026:

| File | Isi | SHA-256 |
|---|---|---|
| `inti.py` | Label dan skor | `8714125b436e1d2903344a94728a45cba9f2621621ee03251de0788291961032` |
| `pembanding.py` | Empat baseline | `695e6e469d4c06642e4ad5273f860285931ddf637bc11c2ae880239e160c3311` |
| `klaim_numerik.py` | Klaim numerik RQ4 | `87e74b1885d74e04b77f1a76f4253a50270756006beab7ea37bd5ff387e6422f` |

**Menjalankan ulang** butuh akses ke repo utama yang privat:

```bash
cd v1-sementara/skrip
REPO_UTAMA=/jalur/ke/idx-stock-ai-agent-research python -B jalankan_semua.py
```

Grafik dan halaman ini bisa dibuat ulang tanpa repo utama, karena hanya membaca file CSV: `python -B 09_grafik.py` lalu `python -B 10_readme.py`.

## 14. Daftar file data

| File | Isi |
|---|---|
| [`tabel_kasus.csv`](v1-sementara/hasil/data/tabel_kasus.csv) | Satu baris per kasus: return dan label T+1 s.d. T+5, RSI-14 dan sinyal RSI, momentum dan sinyalnya, keputusan keenam kombinasi |
| [`ringkasan_kinerja.csv`](v1-sementara/hasil/data/ringkasan_kinerja.csv) | Metrik kinerja T+5 semua agen dan baseline (RQ1, RQ2, RQ3) |
| [`perbandingan_berpasangan.csv`](v1-sementara/hasil/data/perbandingan_berpasangan.csv) | Selisih dan kasus berbeda untuk H1, H2, H3, dan A vs C di T+5 |
| [`kinerja_per_horizon.csv`](v1-sementara/hasil/data/kinerja_per_horizon.csv) | Metrik lengkap (akurasi, Macro-F1, precision, recall, F1) per horizon untuk semua agen dan baseline |
| [`perbandingan_per_horizon.csv`](v1-sementara/hasil/data/perbandingan_per_horizon.csv) | Perbandingan berpasangan H1, H2, H3, dan A vs C per horizon |
| [`confusion_matrix_per_horizon.csv`](v1-sementara/hasil/data/confusion_matrix_per_horizon.csv) | Confusion matrix per horizon untuk semua agen dan baseline |
| [`ketahanan_horizon.csv`](v1-sementara/hasil/data/ketahanan_horizon.csv) | Macro-F1 per horizon dan distribusi label |
| [`ketahanan_ambang.csv`](v1-sementara/hasil/data/ketahanan_ambang.csv) | Macro-F1 per ambang |
| [`perilaku_tools_per_run.csv`](v1-sementara/hasil/data/perilaku_tools_per_run.csv) | Perilaku tools setiap run kondisi A dan B: jumlah panggilan, putaran, pola, query |
| [`ringkasan_perilaku_tools.csv`](v1-sementara/hasil/data/ringkasan_perilaku_tools.csv) | Ringkasan perilaku tools per model dan kondisi |
| [`kesamaan_agen_vs_alur_tetap.csv`](v1-sementara/hasil/data/kesamaan_agen_vs_alur_tetap.csv) | Kesamaan keputusan kondisi A dan C |
| [`konsistensi_u1_u2.csv`](v1-sementara/hasil/data/konsistensi_u1_u2.csv) | Keputusan u1 dan u2 per pasangan |
| [`ringkasan_konsistensi.csv`](v1-sementara/hasil/data/ringkasan_konsistensi.csv) | Ringkasan konsistensi per model dan kondisi |
| [`klaim_numerik_per_narasi.csv`](v1-sementara/hasil/data/klaim_numerik_per_narasi.csv) | Jumlah klaim per narasi dan angka yang tidak ditemukan (tanpa teks narasi) |
| [`ringkasan_klaim_numerik.csv`](v1-sementara/hasil/data/ringkasan_klaim_numerik.csv) | Ringkasan klaim numerik per model |
| [`token_per_run.csv`](v1-sementara/hasil/data/token_per_run.csv) | Token per run dan jumlah percobaan |
| [`ringkasan_token.csv`](v1-sementara/hasil/data/ringkasan_token.csv) | Rata-rata token per model dan kondisi |
| [`paper_trading_horizon_ringkasan.csv`](v1-sementara/hasil/data/paper_trading_horizon_ringkasan.csv) | Simulasi 1: nilai akhir Rp1 juta per strategi per bank per horizon, beserta statistik transaksi |
| [`paper_trading_horizon_transaksi.csv`](v1-sementara/hasil/data/paper_trading_horizon_transaksi.csv) | Simulasi 1: semua transaksi per horizon, termasuk label dan return label sinyalnya |
| [`paper_trading_horizon_kurva_harian.csv`](v1-sementara/hasil/data/paper_trading_horizon_kurva_harian.csv) | Simulasi 1: nilai harian gabungan empat bank per horizon |
| [`paper_trading_ringkasan.csv`](v1-sementara/hasil/data/paper_trading_ringkasan.csv) | Simulasi 2: nilai akhir Rp1 juta per strategi per bank dan gabungannya |
| [`paper_trading_transaksi.csv`](v1-sementara/hasil/data/paper_trading_transaksi.csv) | Simulasi 2: semua transaksi |
| [`paper_trading_kurva_per_bank.csv`](v1-sementara/hasil/data/paper_trading_kurva_per_bank.csv) | Simulasi 2: nilai harian per strategi per bank |
| [`paper_trading_kurva_harian.csv`](v1-sementara/hasil/data/paper_trading_kurva_harian.csv) | Simulasi 2: nilai harian gabungan empat bank |
| [`paper_trading_titik_terendah.csv`](v1-sementara/hasil/data/paper_trading_titik_terendah.csv) | Simulasi 2: titik terendah dan transaksi rugi |
| [`paper_trading_varian_hold_keluar.csv`](v1-sementara/hasil/data/paper_trading_varian_hold_keluar.csv) | Simulasi 2: hasil varian HOLD = keluar |
| [`pergerakan_harga_bank.csv`](v1-sementara/hasil/data/pergerakan_harga_bank.csv) | Perubahan harga tutup harian (%) dari 26 Oktober |

Semua transaksi paper trading juga bisa dibaca sebagai tabel di [daftar transaksi paper trading](v1-sementara/hasil/daftar_transaksi_paper_trading.md). Berita, harga mentah, dan narasi agen tidak dipublikasikan karena memuat konten pihak lain. Harga buka dan tutup hanya dicantumkan pada transaksi simulasi supaya hitungannya bisa dicek.

## 15. Struktur repo, versi, dan lisensi

```text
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

| Versi | Tanggal | Isi |
|---|---|---|
| v1 sementara | 30 November 2026 | Evaluasi deskriptif data 26 Okt – 27 Nov 2026 (berlabel s.d. 20 Nov) |
| v2 final | setelah 11 Desember 2026 | Hasil resmi dari repo utama: data lengkap, uji McNemar + Holm, IK 95%, juri LLM |

Kode dirilis dengan lisensi [MIT](LICENSE). Data, grafik, dan dokumen dirilis dengan lisensi [CC BY 4.0](LICENSE-DATA).
