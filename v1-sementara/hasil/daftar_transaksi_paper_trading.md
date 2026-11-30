# Daftar transaksi paper trading (v1 sementara)

Di luar rancangan penelitian dan bukan saran investasi. Aturan lengkap ada di [README bagian 11](../../README.md#11-di-luar-rq-simulasi-paper-trading-rp1-juta-per-strategi-per-bank). Modal Rp1.000.000 per strategi per bank; biaya beli 0,15% dan jual 0,25%. File ini dibuat otomatis oleh `10_readme.py` dari `paper_trading_horizon_transaksi.csv` dan `paper_trading_transaksi.csv`.

## Daftar isi

- [Simulasi 1, horizon T+5 (utama): 91 transaksi](#simulasi-1-horizon-t5-utama)
- [Simulasi 1, horizon T+1: 323 transaksi](#simulasi-1-horizon-t1)
- [Simulasi 1, horizon T+2: 191 transaksi](#simulasi-1-horizon-t2)
- [Simulasi 1, horizon T+3: 142 transaksi](#simulasi-1-horizon-t3)
- [Simulasi 1, horizon T+4: 112 transaksi](#simulasi-1-horizon-t4)
- [Simulasi 2, ikut sinyal: 46 transaksi](#simulasi-2-ikut-sinyal)

## Simulasi 1, horizon T+5 (utama)

Beli di harga buka T+1, jual di harga tutup T+5.

| No | Strategi | Bank | Sinyal | Label T+5 (return T ke T+5) | Beli (harga buka) | Jual (harga tutup) | Faktor | Return |
|---:|---|---|---|---|---|---|---:|---:|
| 1 | Claude A (agen + berita) | BBCA | 4 Nov | BUY (+8,01%) | 5 Nov @ 5.050 | 11 Nov @ 5.325 | 1,0502 | +5,02% |
| 2 | Claude A (agen + berita) | BBCA | 11 Nov | BUY (+7,98%) | 12 Nov @ 5.325 | 18 Nov @ 5.750 | 1,0755 | +7,55% |
| 3 | Claude A (agen + berita) | BBCA | 20 Nov | BUY (+8,11%) | 23 Nov @ 5.475 | 27 Nov @ 6.000 | 1,0915 | +9,15% |
| 4 | Claude A (agen + berita) | BBRI | 4 Nov | BUY (+6,32%) | 5 Nov @ 2.760 | 11 Nov @ 2.860 | 1,0321 | +3,21% |
| 5 | Claude A (agen + berita) | BBRI | 12 Nov | HOLD (+1,98%) | 13 Nov @ 3.030 | 19 Nov @ 3.090 | 1,0157 | +1,57% |
| 6 | Claude A (agen + berita) | BBRI | 19 Nov | HOLD (−0,32%) | 20 Nov @ 3.060 | 26 Nov @ 3.080 | 1,0025 | +0,25% |
| 7 | Claude A (agen + berita) | BMRI | 26 Okt | SELL (−5,37%) | 27 Okt @ 3.880 | 2 Nov @ 3.700 | 0,9498 | −5,02% |
| 8 | Claude A (agen + berita) | BMRI | 10 Nov | BUY (+5,07%) | 11 Nov @ 3.760 | 17 Nov @ 3.940 | 1,0437 | +4,37% |
| 9 | Claude A (agen + berita) | BMRI | 17 Nov | HOLD (+1,27%) | 18 Nov @ 3.960 | 24 Nov @ 3.990 | 1,0036 | +0,36% |
| 10 | Claude A (agen + berita) | BBNI | 26 Okt | SELL (−5,19%) | 27 Okt @ 3.460 | 2 Nov @ 3.290 | 0,9471 | −5,29% |
| 11 | Claude A (agen + berita) | BBNI | 9 Nov | BUY (+6,51%) | 10 Nov @ 3.400 | 16 Nov @ 3.600 | 1,0546 | +5,46% |
| 12 | Claude A (agen + berita) | BBNI | 16 Nov | HOLD (−1,67%) | 17 Nov @ 3.600 | 23 Nov @ 3.540 | 0,9794 | −2,06% |
| 13 | DeepSeek A (agen + berita) | BBCA | 26 Okt | HOLD (+0,81%) | 27 Okt @ 4.940 | 2 Nov @ 4.980 | 1,0041 | +0,41% |
| 14 | DeepSeek A (agen + berita) | BBCA | 3 Nov | BUY (+9,50%) | 4 Nov @ 4.840 | 10 Nov @ 5.300 | 1,0907 | +9,07% |
| 15 | DeepSeek A (agen + berita) | BBCA | 10 Nov | BUY (+3,77%) | 11 Nov @ 5.350 | 17 Nov @ 5.500 | 1,0239 | +2,39% |
| 16 | DeepSeek A (agen + berita) | BBCA | 17 Nov | BUY (+5,45%) | 18 Nov @ 5.600 | 24 Nov @ 5.800 | 1,0316 | +3,16% |
| 17 | DeepSeek A (agen + berita) | BBRI | 12 Nov | HOLD (+1,98%) | 13 Nov @ 3.030 | 19 Nov @ 3.090 | 1,0157 | +1,57% |
| 18 | DeepSeek A (agen + berita) | BBRI | 19 Nov | HOLD (−0,32%) | 20 Nov @ 3.060 | 26 Nov @ 3.080 | 1,0025 | +0,25% |
| 19 | DeepSeek A (agen + berita) | BMRI | 5 Nov | BUY (+7,76%) | 6 Nov @ 3.580 | 12 Nov @ 3.890 | 1,0823 | +8,23% |
| 20 | DeepSeek A (agen + berita) | BMRI | 12 Nov | HOLD (+0,51%) | 13 Nov @ 3.890 | 19 Nov @ 3.910 | 1,0011 | +0,11% |
| 21 | DeepSeek A (agen + berita) | BMRI | 19 Nov | BUY (+2,05%) | 20 Nov @ 3.890 | 26 Nov @ 3.990 | 1,0216 | +2,16% |
| 22 | DeepSeek A (agen + berita) | BBNI | 5 Nov | BUY (+4,52%) | 6 Nov @ 3.290 | 12 Nov @ 3.470 | 1,0505 | +5,05% |
| 23 | DeepSeek A (agen + berita) | BBNI | 16 Nov | HOLD (−1,67%) | 17 Nov @ 3.600 | 23 Nov @ 3.540 | 0,9794 | −2,06% |
| 24 | Claude B (agen tanpa berita) | BBCA | 11 Nov | BUY (+7,98%) | 12 Nov @ 5.325 | 18 Nov @ 5.750 | 1,0755 | +7,55% |
| 25 | Claude B (agen tanpa berita) | BBRI | 12 Nov | HOLD (+1,98%) | 13 Nov @ 3.030 | 19 Nov @ 3.090 | 1,0157 | +1,57% |
| 26 | Claude B (agen tanpa berita) | BBRI | 20 Nov | HOLD (+0,65%) | 23 Nov @ 3.060 | 27 Nov @ 3.100 | 1,0090 | +0,90% |
| 27 | Claude B (agen tanpa berita) | BMRI | 16 Nov | HOLD (−0,51%) | 17 Nov @ 3.900 | 23 Nov @ 3.880 | 0,9909 | −0,91% |
| 28 | Claude B (agen tanpa berita) | BBNI | 9 Nov | BUY (+6,51%) | 10 Nov @ 3.400 | 16 Nov @ 3.600 | 1,0546 | +5,46% |
| 29 | Claude B (agen tanpa berita) | BBNI | 16 Nov | HOLD (−1,67%) | 17 Nov @ 3.600 | 23 Nov @ 3.540 | 0,9794 | −2,06% |
| 30 | DeepSeek B (agen tanpa berita) | BBCA | 26 Okt | HOLD (+0,81%) | 27 Okt @ 4.940 | 2 Nov @ 4.980 | 1,0041 | +0,41% |
| 31 | DeepSeek B (agen tanpa berita) | BBCA | 3 Nov | BUY (+9,50%) | 4 Nov @ 4.840 | 10 Nov @ 5.300 | 1,0907 | +9,07% |
| 32 | DeepSeek B (agen tanpa berita) | BBCA | 13 Nov | HOLD (+0,91%) | 16 Nov @ 5.500 | 20 Nov @ 5.550 | 1,0051 | +0,51% |
| 33 | DeepSeek B (agen tanpa berita) | BBRI | 12 Nov | HOLD (+1,98%) | 13 Nov @ 3.030 | 19 Nov @ 3.090 | 1,0157 | +1,57% |
| 34 | DeepSeek B (agen tanpa berita) | BBRI | 20 Nov | HOLD (+0,65%) | 23 Nov @ 3.060 | 27 Nov @ 3.100 | 1,0090 | +0,90% |
| 35 | DeepSeek B (agen tanpa berita) | BMRI | 12 Nov | HOLD (+0,51%) | 13 Nov @ 3.890 | 19 Nov @ 3.910 | 1,0011 | +0,11% |
| 36 | DeepSeek B (agen tanpa berita) | BMRI | 19 Nov | BUY (+2,05%) | 20 Nov @ 3.890 | 26 Nov @ 3.990 | 1,0216 | +2,16% |
| 37 | DeepSeek B (agen tanpa berita) | BBNI | 5 Nov | BUY (+4,52%) | 6 Nov @ 3.290 | 12 Nov @ 3.470 | 1,0505 | +5,05% |
| 38 | DeepSeek B (agen tanpa berita) | BBNI | 16 Nov | HOLD (−1,67%) | 17 Nov @ 3.600 | 23 Nov @ 3.540 | 0,9794 | −2,06% |
| 39 | Claude C (alur tetap) | BBCA | 9 Nov | BUY (+5,16%) | 10 Nov @ 5.325 | 16 Nov @ 5.600 | 1,0474 | +4,74% |
| 40 | Claude C (alur tetap) | BBCA | 17 Nov | BUY (+5,45%) | 18 Nov @ 5.600 | 24 Nov @ 5.800 | 1,0316 | +3,16% |
| 41 | Claude C (alur tetap) | BBRI | 26 Okt | SELL (−3,09%) | 27 Okt @ 2.860 | 2 Nov @ 2.820 | 0,9821 | −1,79% |
| 42 | Claude C (alur tetap) | BBRI | 12 Nov | HOLD (+1,98%) | 13 Nov @ 3.030 | 19 Nov @ 3.090 | 1,0157 | +1,57% |
| 43 | Claude C (alur tetap) | BBRI | 19 Nov | HOLD (−0,32%) | 20 Nov @ 3.060 | 26 Nov @ 3.080 | 1,0025 | +0,25% |
| 44 | Claude C (alur tetap) | BMRI | 12 Nov | HOLD (+0,51%) | 13 Nov @ 3.890 | 19 Nov @ 3.910 | 1,0011 | +0,11% |
| 45 | Claude C (alur tetap) | BMRI | 19 Nov | BUY (+2,05%) | 20 Nov @ 3.890 | 26 Nov @ 3.990 | 1,0216 | +2,16% |
| 46 | Claude C (alur tetap) | BBNI | 9 Nov | BUY (+6,51%) | 10 Nov @ 3.400 | 16 Nov @ 3.600 | 1,0546 | +5,46% |
| 47 | Claude C (alur tetap) | BBNI | 16 Nov | HOLD (−1,67%) | 17 Nov @ 3.600 | 23 Nov @ 3.540 | 0,9794 | −2,06% |
| 48 | DeepSeek C (alur tetap) | BBCA | 26 Okt | HOLD (+0,81%) | 27 Okt @ 4.940 | 2 Nov @ 4.980 | 1,0041 | +0,41% |
| 49 | DeepSeek C (alur tetap) | BBCA | 3 Nov | BUY (+9,50%) | 4 Nov @ 4.840 | 10 Nov @ 5.300 | 1,0907 | +9,07% |
| 50 | DeepSeek C (alur tetap) | BBCA | 10 Nov | BUY (+3,77%) | 11 Nov @ 5.350 | 17 Nov @ 5.500 | 1,0239 | +2,39% |
| 51 | DeepSeek C (alur tetap) | BBCA | 19 Nov | BUY (+4,42%) | 20 Nov @ 5.600 | 26 Nov @ 5.900 | 1,0494 | +4,94% |
| 52 | DeepSeek C (alur tetap) | BBRI | 26 Okt | SELL (−3,09%) | 27 Okt @ 2.860 | 2 Nov @ 2.820 | 0,9821 | −1,79% |
| 53 | DeepSeek C (alur tetap) | BBRI | 10 Nov | BUY (+9,93%) | 11 Nov @ 2.850 | 17 Nov @ 3.100 | 1,0834 | +8,34% |
| 54 | DeepSeek C (alur tetap) | BBRI | 17 Nov | HOLD (0,00%) | 18 Nov @ 3.110 | 24 Nov @ 3.100 | 0,9928 | −0,72% |
| 55 | DeepSeek C (alur tetap) | BMRI | 9 Nov | BUY (+5,12%) | 10 Nov @ 3.720 | 16 Nov @ 3.900 | 1,0442 | +4,42% |
| 56 | DeepSeek C (alur tetap) | BMRI | 16 Nov | HOLD (−0,51%) | 17 Nov @ 3.900 | 23 Nov @ 3.880 | 0,9909 | −0,91% |
| 57 | DeepSeek C (alur tetap) | BBNI | 26 Okt | SELL (−5,19%) | 27 Okt @ 3.460 | 2 Nov @ 3.290 | 0,9471 | −5,29% |
| 58 | DeepSeek C (alur tetap) | BBNI | 5 Nov | BUY (+4,52%) | 6 Nov @ 3.290 | 12 Nov @ 3.470 | 1,0505 | +5,05% |
| 59 | DeepSeek C (alur tetap) | BBNI | 16 Nov | HOLD (−1,67%) | 17 Nov @ 3.600 | 23 Nov @ 3.540 | 0,9794 | −2,06% |
| 60 | RSI | BBCA | 26 Okt | HOLD (+0,81%) | 27 Okt @ 4.940 | 2 Nov @ 4.980 | 1,0041 | +0,41% |
| 61 | RSI | BBCA | 3 Nov | BUY (+9,50%) | 4 Nov @ 4.840 | 10 Nov @ 5.300 | 1,0907 | +9,07% |
| 62 | Momentum 5 hari | BBCA | 26 Okt | HOLD (+0,81%) | 27 Okt @ 4.940 | 2 Nov @ 4.980 | 1,0041 | +0,41% |
| 63 | Momentum 5 hari | BBCA | 5 Nov | BUY (+6,83%) | 6 Nov @ 5.025 | 12 Nov @ 5.475 | 1,0852 | +8,52% |
| 64 | Momentum 5 hari | BBCA | 12 Nov | BUY (+3,20%) | 13 Nov @ 5.475 | 19 Nov @ 5.650 | 1,0278 | +2,78% |
| 65 | Momentum 5 hari | BBCA | 19 Nov | BUY (+4,42%) | 20 Nov @ 5.600 | 26 Nov @ 5.900 | 1,0494 | +4,94% |
| 66 | Momentum 5 hari | BBRI | 26 Okt | SELL (−3,09%) | 27 Okt @ 2.860 | 2 Nov @ 2.820 | 0,9821 | −1,79% |
| 67 | Momentum 5 hari | BBRI | 10 Nov | BUY (+9,93%) | 11 Nov @ 2.850 | 17 Nov @ 3.100 | 1,0834 | +8,34% |
| 68 | Momentum 5 hari | BBRI | 17 Nov | HOLD (0,00%) | 18 Nov @ 3.110 | 24 Nov @ 3.100 | 0,9928 | −0,72% |
| 69 | Momentum 5 hari | BMRI | 26 Okt | SELL (−5,37%) | 27 Okt @ 3.880 | 2 Nov @ 3.700 | 0,9498 | −5,02% |
| 70 | Momentum 5 hari | BMRI | 10 Nov | BUY (+5,07%) | 11 Nov @ 3.760 | 17 Nov @ 3.940 | 1,0437 | +4,37% |
| 71 | Momentum 5 hari | BMRI | 17 Nov | HOLD (+1,27%) | 18 Nov @ 3.960 | 24 Nov @ 3.990 | 1,0036 | +0,36% |
| 72 | Momentum 5 hari | BBNI | 26 Okt | SELL (−5,19%) | 27 Okt @ 3.460 | 2 Nov @ 3.290 | 0,9471 | −5,29% |
| 73 | Momentum 5 hari | BBNI | 5 Nov | BUY (+4,52%) | 6 Nov @ 3.290 | 12 Nov @ 3.470 | 1,0505 | +5,05% |
| 74 | Momentum 5 hari | BBNI | 12 Nov | BUY (+3,17%) | 13 Nov @ 3.480 | 19 Nov @ 3.580 | 1,0246 | +2,46% |
| 75 | Momentum 5 hari | BBNI | 19 Nov | HOLD (0,00%) | 20 Nov @ 3.570 | 26 Nov @ 3.580 | 0,9988 | −0,12% |
| 76 | Selalu BUY | BBCA | 26 Okt | HOLD (+0,81%) | 27 Okt @ 4.940 | 2 Nov @ 4.980 | 1,0041 | +0,41% |
| 77 | Selalu BUY | BBCA | 2 Nov | BUY (+6,93%) | 3 Nov @ 5.050 | 9 Nov @ 5.325 | 1,0502 | +5,02% |
| 78 | Selalu BUY | BBCA | 9 Nov | BUY (+5,16%) | 10 Nov @ 5.325 | 16 Nov @ 5.600 | 1,0474 | +4,74% |
| 79 | Selalu BUY | BBCA | 16 Nov | HOLD (+1,34%) | 17 Nov @ 5.575 | 23 Nov @ 5.675 | 1,0139 | +1,39% |
| 80 | Selalu BUY | BBRI | 26 Okt | SELL (−3,09%) | 27 Okt @ 2.860 | 2 Nov @ 2.820 | 0,9821 | −1,79% |
| 81 | Selalu BUY | BBRI | 2 Nov | HOLD (0,00%) | 3 Nov @ 2.840 | 9 Nov @ 2.820 | 0,9890 | −1,10% |
| 82 | Selalu BUY | BBRI | 9 Nov | BUY (+9,93%) | 10 Nov @ 2.830 | 16 Nov @ 3.100 | 1,0910 | +9,10% |
| 83 | Selalu BUY | BBRI | 16 Nov | HOLD (−0,97%) | 17 Nov @ 3.100 | 23 Nov @ 3.070 | 0,9864 | −1,36% |
| 84 | Selalu BUY | BMRI | 26 Okt | SELL (−5,37%) | 27 Okt @ 3.880 | 2 Nov @ 3.700 | 0,9498 | −5,02% |
| 85 | Selalu BUY | BMRI | 2 Nov | HOLD (+0,27%) | 3 Nov @ 3.710 | 9 Nov @ 3.710 | 0,9960 | −0,40% |
| 86 | Selalu BUY | BMRI | 9 Nov | BUY (+5,12%) | 10 Nov @ 3.720 | 16 Nov @ 3.900 | 1,0442 | +4,42% |
| 87 | Selalu BUY | BMRI | 16 Nov | HOLD (−0,51%) | 17 Nov @ 3.900 | 23 Nov @ 3.880 | 0,9909 | −0,91% |
| 88 | Selalu BUY | BBNI | 26 Okt | SELL (−5,19%) | 27 Okt @ 3.460 | 2 Nov @ 3.290 | 0,9471 | −5,29% |
| 89 | Selalu BUY | BBNI | 2 Nov | BUY (+2,74%) | 3 Nov @ 3.320 | 9 Nov @ 3.380 | 1,0140 | +1,40% |
| 90 | Selalu BUY | BBNI | 9 Nov | BUY (+6,51%) | 10 Nov @ 3.400 | 16 Nov @ 3.600 | 1,0546 | +5,46% |
| 91 | Selalu BUY | BBNI | 16 Nov | HOLD (−1,67%) | 17 Nov @ 3.600 | 23 Nov @ 3.540 | 0,9794 | −2,06% |

## Simulasi 1, horizon T+1

Beli di harga buka T+1, jual di harga tutup T+1.

| No | Strategi | Bank | Sinyal | Label T+1 (return T ke T+1) | Beli (harga buka) | Jual (harga tutup) | Faktor | Return |
|---:|---|---|---|---|---|---|---:|---:|
| 1 | Claude A (agen + berita) | BBCA | 4 Nov | BUY (+3,96%) | 5 Nov @ 5.050 | 5 Nov @ 5.125 | 1,0108 | +1,08% |
| 2 | Claude A (agen + berita) | BBCA | 5 Nov | HOLD (+1,46%) | 6 Nov @ 5.025 | 6 Nov @ 5.200 | 1,0307 | +3,07% |
| 3 | Claude A (agen + berita) | BBCA | 9 Nov | HOLD (−0,47%) | 10 Nov @ 5.325 | 10 Nov @ 5.300 | 0,9913 | −0,87% |
| 4 | Claude A (agen + berita) | BBCA | 10 Nov | HOLD (+0,47%) | 11 Nov @ 5.350 | 11 Nov @ 5.325 | 0,9914 | −0,86% |
| 5 | Claude A (agen + berita) | BBCA | 11 Nov | BUY (+2,82%) | 12 Nov @ 5.325 | 12 Nov @ 5.475 | 1,0241 | +2,41% |
| 6 | Claude A (agen + berita) | BBCA | 12 Nov | HOLD (+0,46%) | 13 Nov @ 5.475 | 13 Nov @ 5.500 | 1,0006 | +0,06% |
| 7 | Claude A (agen + berita) | BBCA | 13 Nov | HOLD (+1,82%) | 16 Nov @ 5.500 | 16 Nov @ 5.600 | 1,0141 | +1,41% |
| 8 | Claude A (agen + berita) | BBCA | 17 Nov | BUY (+4,55%) | 18 Nov @ 5.600 | 18 Nov @ 5.750 | 1,0227 | +2,27% |
| 9 | Claude A (agen + berita) | BBCA | 20 Nov | BUY (+2,25%) | 23 Nov @ 5.475 | 23 Nov @ 5.675 | 1,0324 | +3,24% |
| 10 | Claude A (agen + berita) | BBRI | 4 Nov | HOLD (+0,74%) | 5 Nov @ 2.760 | 5 Nov @ 2.710 | 0,9780 | −2,20% |
| 11 | Claude A (agen + berita) | BBRI | 12 Nov | HOLD (+0,99%) | 13 Nov @ 3.030 | 13 Nov @ 3.060 | 1,0059 | +0,59% |
| 12 | Claude A (agen + berita) | BBRI | 13 Nov | HOLD (+1,31%) | 16 Nov @ 3.060 | 16 Nov @ 3.100 | 1,0090 | +0,90% |
| 13 | Claude A (agen + berita) | BBRI | 16 Nov | HOLD (0,00%) | 17 Nov @ 3.100 | 17 Nov @ 3.100 | 0,9960 | −0,40% |
| 14 | Claude A (agen + berita) | BBRI | 17 Nov | HOLD (−1,94%) | 18 Nov @ 3.110 | 18 Nov @ 3.040 | 0,9736 | −2,64% |
| 15 | Claude A (agen + berita) | BBRI | 19 Nov | HOLD (−0,32%) | 20 Nov @ 3.060 | 20 Nov @ 3.080 | 1,0025 | +0,25% |
| 16 | Claude A (agen + berita) | BBRI | 20 Nov | HOLD (−0,32%) | 23 Nov @ 3.060 | 23 Nov @ 3.070 | 0,9993 | −0,07% |
| 17 | Claude A (agen + berita) | BMRI | 26 Okt | HOLD (−1,02%) | 27 Okt @ 3.880 | 27 Okt @ 3.870 | 0,9934 | −0,66% |
| 18 | Claude A (agen + berita) | BMRI | 27 Okt | HOLD (−0,78%) | 28 Okt @ 3.810 | 28 Okt @ 3.840 | 1,0038 | +0,38% |
| 19 | Claude A (agen + berita) | BMRI | 10 Nov | HOLD (+0,53%) | 11 Nov @ 3.760 | 11 Nov @ 3.770 | 0,9987 | −0,13% |
| 20 | Claude A (agen + berita) | BMRI | 11 Nov | BUY (+3,18%) | 12 Nov @ 3.770 | 12 Nov @ 3.890 | 1,0277 | +2,77% |
| 21 | Claude A (agen + berita) | BMRI | 12 Nov | HOLD (0,00%) | 13 Nov @ 3.890 | 13 Nov @ 3.890 | 0,9960 | −0,40% |
| 22 | Claude A (agen + berita) | BMRI | 13 Nov | HOLD (+0,26%) | 16 Nov @ 3.900 | 16 Nov @ 3.900 | 0,9960 | −0,40% |
| 23 | Claude A (agen + berita) | BMRI | 16 Nov | HOLD (+1,03%) | 17 Nov @ 3.900 | 17 Nov @ 3.940 | 1,0062 | +0,62% |
| 24 | Claude A (agen + berita) | BMRI | 17 Nov | HOLD (−0,51%) | 18 Nov @ 3.960 | 18 Nov @ 3.920 | 0,9859 | −1,41% |
| 25 | Claude A (agen + berita) | BMRI | 19 Nov | HOLD (−0,51%) | 20 Nov @ 3.890 | 20 Nov @ 3.890 | 0,9960 | −0,40% |
| 26 | Claude A (agen + berita) | BBNI | 26 Okt | SELL (−4,61%) | 27 Okt @ 3.460 | 27 Okt @ 3.310 | 0,9528 | −4,72% |
| 27 | Claude A (agen + berita) | BBNI | 9 Nov | HOLD (+0,59%) | 10 Nov @ 3.400 | 10 Nov @ 3.400 | 0,9960 | −0,40% |
| 28 | Claude A (agen + berita) | BBNI | 10 Nov | HOLD (−0,88%) | 11 Nov @ 3.400 | 11 Nov @ 3.370 | 0,9872 | −1,28% |
| 29 | Claude A (agen + berita) | BBNI | 12 Nov | HOLD (+1,73%) | 13 Nov @ 3.480 | 13 Nov @ 3.530 | 1,0103 | +1,03% |
| 30 | Claude A (agen + berita) | BBNI | 13 Nov | HOLD (+1,98%) | 16 Nov @ 3.530 | 16 Nov @ 3.600 | 1,0158 | +1,58% |
| 31 | Claude A (agen + berita) | BBNI | 16 Nov | HOLD (+1,11%) | 17 Nov @ 3.600 | 17 Nov @ 3.640 | 1,0071 | +0,71% |
| 32 | Claude A (agen + berita) | BBNI | 17 Nov | HOLD (−1,92%) | 18 Nov @ 3.640 | 18 Nov @ 3.570 | 0,9769 | −2,31% |
| 33 | Claude A (agen + berita) | BBNI | 18 Nov | HOLD (+0,28%) | 19 Nov @ 3.570 | 19 Nov @ 3.580 | 0,9988 | −0,12% |
| 34 | Claude A (agen + berita) | BBNI | 19 Nov | HOLD (−0,56%) | 20 Nov @ 3.570 | 20 Nov @ 3.560 | 0,9932 | −0,68% |
| 35 | Claude A (agen + berita) | BBNI | 20 Nov | HOLD (−0,56%) | 23 Nov @ 3.550 | 23 Nov @ 3.540 | 0,9932 | −0,68% |
| 36 | Claude A (agen + berita) | BBNI | 26 Nov | HOLD (+0,84%) | 27 Nov @ 3.580 | 27 Nov @ 3.610 | 1,0044 | +0,44% |
| 37 | DeepSeek A (agen + berita) | BBCA | 26 Okt | HOLD (−0,81%) | 27 Okt @ 4.940 | 27 Okt @ 4.900 | 0,9879 | −1,21% |
| 38 | DeepSeek A (agen + berita) | BBCA | 3 Nov | HOLD (+1,86%) | 4 Nov @ 4.840 | 4 Nov @ 4.930 | 1,0145 | +1,45% |
| 39 | DeepSeek A (agen + berita) | BBCA | 9 Nov | HOLD (−0,47%) | 10 Nov @ 5.325 | 10 Nov @ 5.300 | 0,9913 | −0,87% |
| 40 | DeepSeek A (agen + berita) | BBCA | 10 Nov | HOLD (+0,47%) | 11 Nov @ 5.350 | 11 Nov @ 5.325 | 0,9914 | −0,86% |
| 41 | DeepSeek A (agen + berita) | BBCA | 11 Nov | BUY (+2,82%) | 12 Nov @ 5.325 | 12 Nov @ 5.475 | 1,0241 | +2,41% |
| 42 | DeepSeek A (agen + berita) | BBCA | 12 Nov | HOLD (+0,46%) | 13 Nov @ 5.475 | 13 Nov @ 5.500 | 1,0006 | +0,06% |
| 43 | DeepSeek A (agen + berita) | BBCA | 13 Nov | HOLD (+1,82%) | 16 Nov @ 5.500 | 16 Nov @ 5.600 | 1,0141 | +1,41% |
| 44 | DeepSeek A (agen + berita) | BBCA | 17 Nov | BUY (+4,55%) | 18 Nov @ 5.600 | 18 Nov @ 5.750 | 1,0227 | +2,27% |
| 45 | DeepSeek A (agen + berita) | BBCA | 20 Nov | BUY (+2,25%) | 23 Nov @ 5.475 | 23 Nov @ 5.675 | 1,0324 | +3,24% |
| 46 | DeepSeek A (agen + berita) | BBRI | 12 Nov | HOLD (+0,99%) | 13 Nov @ 3.030 | 13 Nov @ 3.060 | 1,0059 | +0,59% |
| 47 | DeepSeek A (agen + berita) | BBRI | 13 Nov | HOLD (+1,31%) | 16 Nov @ 3.060 | 16 Nov @ 3.100 | 1,0090 | +0,90% |
| 48 | DeepSeek A (agen + berita) | BBRI | 16 Nov | HOLD (0,00%) | 17 Nov @ 3.100 | 17 Nov @ 3.100 | 0,9960 | −0,40% |
| 49 | DeepSeek A (agen + berita) | BBRI | 17 Nov | HOLD (−1,94%) | 18 Nov @ 3.110 | 18 Nov @ 3.040 | 0,9736 | −2,64% |
| 50 | DeepSeek A (agen + berita) | BBRI | 19 Nov | HOLD (−0,32%) | 20 Nov @ 3.060 | 20 Nov @ 3.080 | 1,0025 | +0,25% |
| 51 | DeepSeek A (agen + berita) | BBRI | 20 Nov | HOLD (−0,32%) | 23 Nov @ 3.060 | 23 Nov @ 3.070 | 0,9993 | −0,07% |
| 52 | DeepSeek A (agen + berita) | BMRI | 5 Nov | BUY (+2,49%) | 6 Nov @ 3.580 | 6 Nov @ 3.700 | 1,0294 | +2,94% |
| 53 | DeepSeek A (agen + berita) | BMRI | 12 Nov | HOLD (0,00%) | 13 Nov @ 3.890 | 13 Nov @ 3.890 | 0,9960 | −0,40% |
| 54 | DeepSeek A (agen + berita) | BMRI | 13 Nov | HOLD (+0,26%) | 16 Nov @ 3.900 | 16 Nov @ 3.900 | 0,9960 | −0,40% |
| 55 | DeepSeek A (agen + berita) | BMRI | 16 Nov | HOLD (+1,03%) | 17 Nov @ 3.900 | 17 Nov @ 3.940 | 1,0062 | +0,62% |
| 56 | DeepSeek A (agen + berita) | BMRI | 17 Nov | HOLD (−0,51%) | 18 Nov @ 3.960 | 18 Nov @ 3.920 | 0,9859 | −1,41% |
| 57 | DeepSeek A (agen + berita) | BMRI | 19 Nov | HOLD (−0,51%) | 20 Nov @ 3.890 | 20 Nov @ 3.890 | 0,9960 | −0,40% |
| 58 | DeepSeek A (agen + berita) | BMRI | 20 Nov | HOLD (−0,26%) | 23 Nov @ 3.850 | 23 Nov @ 3.880 | 1,0038 | +0,38% |
| 59 | DeepSeek A (agen + berita) | BBNI | 5 Nov | BUY (+2,41%) | 6 Nov @ 3.290 | 6 Nov @ 3.400 | 1,0293 | +2,93% |
| 60 | DeepSeek A (agen + berita) | BBNI | 10 Nov | HOLD (−0,88%) | 11 Nov @ 3.400 | 11 Nov @ 3.370 | 0,9872 | −1,28% |
| 61 | DeepSeek A (agen + berita) | BBNI | 16 Nov | HOLD (+1,11%) | 17 Nov @ 3.600 | 17 Nov @ 3.640 | 1,0071 | +0,71% |
| 62 | DeepSeek A (agen + berita) | BBNI | 17 Nov | HOLD (−1,92%) | 18 Nov @ 3.640 | 18 Nov @ 3.570 | 0,9769 | −2,31% |
| 63 | DeepSeek A (agen + berita) | BBNI | 18 Nov | HOLD (+0,28%) | 19 Nov @ 3.570 | 19 Nov @ 3.580 | 0,9988 | −0,12% |
| 64 | DeepSeek A (agen + berita) | BBNI | 19 Nov | HOLD (−0,56%) | 20 Nov @ 3.570 | 20 Nov @ 3.560 | 0,9932 | −0,68% |
| 65 | DeepSeek A (agen + berita) | BBNI | 20 Nov | HOLD (−0,56%) | 23 Nov @ 3.550 | 23 Nov @ 3.540 | 0,9932 | −0,68% |
| 66 | DeepSeek A (agen + berita) | BBNI | 26 Nov | HOLD (+0,84%) | 27 Nov @ 3.580 | 27 Nov @ 3.610 | 1,0044 | +0,44% |
| 67 | Claude B (agen tanpa berita) | BBCA | 11 Nov | BUY (+2,82%) | 12 Nov @ 5.325 | 12 Nov @ 5.475 | 1,0241 | +2,41% |
| 68 | Claude B (agen tanpa berita) | BBCA | 12 Nov | HOLD (+0,46%) | 13 Nov @ 5.475 | 13 Nov @ 5.500 | 1,0006 | +0,06% |
| 69 | Claude B (agen tanpa berita) | BBCA | 13 Nov | HOLD (+1,82%) | 16 Nov @ 5.500 | 16 Nov @ 5.600 | 1,0141 | +1,41% |
| 70 | Claude B (agen tanpa berita) | BBCA | 17 Nov | BUY (+4,55%) | 18 Nov @ 5.600 | 18 Nov @ 5.750 | 1,0227 | +2,27% |
| 71 | Claude B (agen tanpa berita) | BBRI | 12 Nov | HOLD (+0,99%) | 13 Nov @ 3.030 | 13 Nov @ 3.060 | 1,0059 | +0,59% |
| 72 | Claude B (agen tanpa berita) | BBRI | 13 Nov | HOLD (+1,31%) | 16 Nov @ 3.060 | 16 Nov @ 3.100 | 1,0090 | +0,90% |
| 73 | Claude B (agen tanpa berita) | BBRI | 16 Nov | HOLD (0,00%) | 17 Nov @ 3.100 | 17 Nov @ 3.100 | 0,9960 | −0,40% |
| 74 | Claude B (agen tanpa berita) | BBRI | 17 Nov | HOLD (−1,94%) | 18 Nov @ 3.110 | 18 Nov @ 3.040 | 0,9736 | −2,64% |
| 75 | Claude B (agen tanpa berita) | BBRI | 18 Nov | HOLD (+1,64%) | 19 Nov @ 3.040 | 19 Nov @ 3.090 | 1,0124 | +1,24% |
| 76 | Claude B (agen tanpa berita) | BBRI | 20 Nov | HOLD (−0,32%) | 23 Nov @ 3.060 | 23 Nov @ 3.070 | 0,9993 | −0,07% |
| 77 | Claude B (agen tanpa berita) | BMRI | 16 Nov | HOLD (+1,03%) | 17 Nov @ 3.900 | 17 Nov @ 3.940 | 1,0062 | +0,62% |
| 78 | Claude B (agen tanpa berita) | BMRI | 17 Nov | HOLD (−0,51%) | 18 Nov @ 3.960 | 18 Nov @ 3.920 | 0,9859 | −1,41% |
| 79 | Claude B (agen tanpa berita) | BMRI | 19 Nov | HOLD (−0,51%) | 20 Nov @ 3.890 | 20 Nov @ 3.890 | 0,9960 | −0,40% |
| 80 | Claude B (agen tanpa berita) | BBNI | 9 Nov | HOLD (+0,59%) | 10 Nov @ 3.400 | 10 Nov @ 3.400 | 0,9960 | −0,40% |
| 81 | Claude B (agen tanpa berita) | BBNI | 10 Nov | HOLD (−0,88%) | 11 Nov @ 3.400 | 11 Nov @ 3.370 | 0,9872 | −1,28% |
| 82 | Claude B (agen tanpa berita) | BBNI | 12 Nov | HOLD (+1,73%) | 13 Nov @ 3.480 | 13 Nov @ 3.530 | 1,0103 | +1,03% |
| 83 | Claude B (agen tanpa berita) | BBNI | 13 Nov | HOLD (+1,98%) | 16 Nov @ 3.530 | 16 Nov @ 3.600 | 1,0158 | +1,58% |
| 84 | Claude B (agen tanpa berita) | BBNI | 16 Nov | HOLD (+1,11%) | 17 Nov @ 3.600 | 17 Nov @ 3.640 | 1,0071 | +0,71% |
| 85 | Claude B (agen tanpa berita) | BBNI | 17 Nov | HOLD (−1,92%) | 18 Nov @ 3.640 | 18 Nov @ 3.570 | 0,9769 | −2,31% |
| 86 | Claude B (agen tanpa berita) | BBNI | 18 Nov | HOLD (+0,28%) | 19 Nov @ 3.570 | 19 Nov @ 3.580 | 0,9988 | −0,12% |
| 87 | Claude B (agen tanpa berita) | BBNI | 19 Nov | HOLD (−0,56%) | 20 Nov @ 3.570 | 20 Nov @ 3.560 | 0,9932 | −0,68% |
| 88 | Claude B (agen tanpa berita) | BBNI | 20 Nov | HOLD (−0,56%) | 23 Nov @ 3.550 | 23 Nov @ 3.540 | 0,9932 | −0,68% |
| 89 | DeepSeek B (agen tanpa berita) | BBCA | 26 Okt | HOLD (−0,81%) | 27 Okt @ 4.940 | 27 Okt @ 4.900 | 0,9879 | −1,21% |
| 90 | DeepSeek B (agen tanpa berita) | BBCA | 3 Nov | HOLD (+1,86%) | 4 Nov @ 4.840 | 4 Nov @ 4.930 | 1,0145 | +1,45% |
| 91 | DeepSeek B (agen tanpa berita) | BBCA | 13 Nov | HOLD (+1,82%) | 16 Nov @ 5.500 | 16 Nov @ 5.600 | 1,0141 | +1,41% |
| 92 | DeepSeek B (agen tanpa berita) | BBCA | 17 Nov | BUY (+4,55%) | 18 Nov @ 5.600 | 18 Nov @ 5.750 | 1,0227 | +2,27% |
| 93 | DeepSeek B (agen tanpa berita) | BBRI | 12 Nov | HOLD (+0,99%) | 13 Nov @ 3.030 | 13 Nov @ 3.060 | 1,0059 | +0,59% |
| 94 | DeepSeek B (agen tanpa berita) | BBRI | 13 Nov | HOLD (+1,31%) | 16 Nov @ 3.060 | 16 Nov @ 3.100 | 1,0090 | +0,90% |
| 95 | DeepSeek B (agen tanpa berita) | BBRI | 16 Nov | HOLD (0,00%) | 17 Nov @ 3.100 | 17 Nov @ 3.100 | 0,9960 | −0,40% |
| 96 | DeepSeek B (agen tanpa berita) | BBRI | 17 Nov | HOLD (−1,94%) | 18 Nov @ 3.110 | 18 Nov @ 3.040 | 0,9736 | −2,64% |
| 97 | DeepSeek B (agen tanpa berita) | BBRI | 18 Nov | HOLD (+1,64%) | 19 Nov @ 3.040 | 19 Nov @ 3.090 | 1,0124 | +1,24% |
| 98 | DeepSeek B (agen tanpa berita) | BBRI | 20 Nov | HOLD (−0,32%) | 23 Nov @ 3.060 | 23 Nov @ 3.070 | 0,9993 | −0,07% |
| 99 | DeepSeek B (agen tanpa berita) | BMRI | 12 Nov | HOLD (0,00%) | 13 Nov @ 3.890 | 13 Nov @ 3.890 | 0,9960 | −0,40% |
| 100 | DeepSeek B (agen tanpa berita) | BMRI | 17 Nov | HOLD (−0,51%) | 18 Nov @ 3.960 | 18 Nov @ 3.920 | 0,9859 | −1,41% |
| 101 | DeepSeek B (agen tanpa berita) | BMRI | 19 Nov | HOLD (−0,51%) | 20 Nov @ 3.890 | 20 Nov @ 3.890 | 0,9960 | −0,40% |
| 102 | DeepSeek B (agen tanpa berita) | BMRI | 20 Nov | HOLD (−0,26%) | 23 Nov @ 3.850 | 23 Nov @ 3.880 | 1,0038 | +0,38% |
| 103 | DeepSeek B (agen tanpa berita) | BBNI | 5 Nov | BUY (+2,41%) | 6 Nov @ 3.290 | 6 Nov @ 3.400 | 1,0293 | +2,93% |
| 104 | DeepSeek B (agen tanpa berita) | BBNI | 9 Nov | HOLD (+0,59%) | 10 Nov @ 3.400 | 10 Nov @ 3.400 | 0,9960 | −0,40% |
| 105 | DeepSeek B (agen tanpa berita) | BBNI | 16 Nov | HOLD (+1,11%) | 17 Nov @ 3.600 | 17 Nov @ 3.640 | 1,0071 | +0,71% |
| 106 | DeepSeek B (agen tanpa berita) | BBNI | 17 Nov | HOLD (−1,92%) | 18 Nov @ 3.640 | 18 Nov @ 3.570 | 0,9769 | −2,31% |
| 107 | DeepSeek B (agen tanpa berita) | BBNI | 19 Nov | HOLD (−0,56%) | 20 Nov @ 3.570 | 20 Nov @ 3.560 | 0,9932 | −0,68% |
| 108 | DeepSeek B (agen tanpa berita) | BBNI | 20 Nov | HOLD (−0,56%) | 23 Nov @ 3.550 | 23 Nov @ 3.540 | 0,9932 | −0,68% |
| 109 | DeepSeek B (agen tanpa berita) | BBNI | 26 Nov | HOLD (+0,84%) | 27 Nov @ 3.580 | 27 Nov @ 3.610 | 1,0044 | +0,44% |
| 110 | Claude C (alur tetap) | BBCA | 9 Nov | HOLD (−0,47%) | 10 Nov @ 5.325 | 10 Nov @ 5.300 | 0,9913 | −0,87% |
| 111 | Claude C (alur tetap) | BBCA | 10 Nov | HOLD (+0,47%) | 11 Nov @ 5.350 | 11 Nov @ 5.325 | 0,9914 | −0,86% |
| 112 | Claude C (alur tetap) | BBCA | 11 Nov | BUY (+2,82%) | 12 Nov @ 5.325 | 12 Nov @ 5.475 | 1,0241 | +2,41% |
| 113 | Claude C (alur tetap) | BBCA | 12 Nov | HOLD (+0,46%) | 13 Nov @ 5.475 | 13 Nov @ 5.500 | 1,0006 | +0,06% |
| 114 | Claude C (alur tetap) | BBCA | 13 Nov | HOLD (+1,82%) | 16 Nov @ 5.500 | 16 Nov @ 5.600 | 1,0141 | +1,41% |
| 115 | Claude C (alur tetap) | BBCA | 17 Nov | BUY (+4,55%) | 18 Nov @ 5.600 | 18 Nov @ 5.750 | 1,0227 | +2,27% |
| 116 | Claude C (alur tetap) | BBCA | 20 Nov | BUY (+2,25%) | 23 Nov @ 5.475 | 23 Nov @ 5.675 | 1,0324 | +3,24% |
| 117 | Claude C (alur tetap) | BBRI | 26 Okt | HOLD (−0,34%) | 27 Okt @ 2.860 | 27 Okt @ 2.900 | 1,0099 | +0,99% |
| 118 | Claude C (alur tetap) | BBRI | 12 Nov | HOLD (+0,99%) | 13 Nov @ 3.030 | 13 Nov @ 3.060 | 1,0059 | +0,59% |
| 119 | Claude C (alur tetap) | BBRI | 16 Nov | HOLD (0,00%) | 17 Nov @ 3.100 | 17 Nov @ 3.100 | 0,9960 | −0,40% |
| 120 | Claude C (alur tetap) | BBRI | 17 Nov | HOLD (−1,94%) | 18 Nov @ 3.110 | 18 Nov @ 3.040 | 0,9736 | −2,64% |
| 121 | Claude C (alur tetap) | BBRI | 18 Nov | HOLD (+1,64%) | 19 Nov @ 3.040 | 19 Nov @ 3.090 | 1,0124 | +1,24% |
| 122 | Claude C (alur tetap) | BBRI | 19 Nov | HOLD (−0,32%) | 20 Nov @ 3.060 | 20 Nov @ 3.080 | 1,0025 | +0,25% |
| 123 | Claude C (alur tetap) | BBRI | 20 Nov | HOLD (−0,32%) | 23 Nov @ 3.060 | 23 Nov @ 3.070 | 0,9993 | −0,07% |
| 124 | Claude C (alur tetap) | BMRI | 12 Nov | HOLD (0,00%) | 13 Nov @ 3.890 | 13 Nov @ 3.890 | 0,9960 | −0,40% |
| 125 | Claude C (alur tetap) | BMRI | 13 Nov | HOLD (+0,26%) | 16 Nov @ 3.900 | 16 Nov @ 3.900 | 0,9960 | −0,40% |
| 126 | Claude C (alur tetap) | BMRI | 16 Nov | HOLD (+1,03%) | 17 Nov @ 3.900 | 17 Nov @ 3.940 | 1,0062 | +0,62% |
| 127 | Claude C (alur tetap) | BMRI | 17 Nov | HOLD (−0,51%) | 18 Nov @ 3.960 | 18 Nov @ 3.920 | 0,9859 | −1,41% |
| 128 | Claude C (alur tetap) | BMRI | 19 Nov | HOLD (−0,51%) | 20 Nov @ 3.890 | 20 Nov @ 3.890 | 0,9960 | −0,40% |
| 129 | Claude C (alur tetap) | BMRI | 20 Nov | HOLD (−0,26%) | 23 Nov @ 3.850 | 23 Nov @ 3.880 | 1,0038 | +0,38% |
| 130 | Claude C (alur tetap) | BBNI | 9 Nov | HOLD (+0,59%) | 10 Nov @ 3.400 | 10 Nov @ 3.400 | 0,9960 | −0,40% |
| 131 | Claude C (alur tetap) | BBNI | 12 Nov | HOLD (+1,73%) | 13 Nov @ 3.480 | 13 Nov @ 3.530 | 1,0103 | +1,03% |
| 132 | Claude C (alur tetap) | BBNI | 13 Nov | HOLD (+1,98%) | 16 Nov @ 3.530 | 16 Nov @ 3.600 | 1,0158 | +1,58% |
| 133 | Claude C (alur tetap) | BBNI | 16 Nov | HOLD (+1,11%) | 17 Nov @ 3.600 | 17 Nov @ 3.640 | 1,0071 | +0,71% |
| 134 | Claude C (alur tetap) | BBNI | 17 Nov | HOLD (−1,92%) | 18 Nov @ 3.640 | 18 Nov @ 3.570 | 0,9769 | −2,31% |
| 135 | Claude C (alur tetap) | BBNI | 18 Nov | HOLD (+0,28%) | 19 Nov @ 3.570 | 19 Nov @ 3.580 | 0,9988 | −0,12% |
| 136 | Claude C (alur tetap) | BBNI | 19 Nov | HOLD (−0,56%) | 20 Nov @ 3.570 | 20 Nov @ 3.560 | 0,9932 | −0,68% |
| 137 | Claude C (alur tetap) | BBNI | 20 Nov | HOLD (−0,56%) | 23 Nov @ 3.550 | 23 Nov @ 3.540 | 0,9932 | −0,68% |
| 138 | DeepSeek C (alur tetap) | BBCA | 26 Okt | HOLD (−0,81%) | 27 Okt @ 4.940 | 27 Okt @ 4.900 | 0,9879 | −1,21% |
| 139 | DeepSeek C (alur tetap) | BBCA | 27 Okt | BUY (+7,65%) | 28 Okt @ 4.920 | 28 Okt @ 5.275 | 1,0679 | +6,79% |
| 140 | DeepSeek C (alur tetap) | BBCA | 28 Okt | SELL (−6,35%) | 29 Okt @ 5.275 | 29 Okt @ 4.940 | 0,9328 | −6,72% |
| 141 | DeepSeek C (alur tetap) | BBCA | 3 Nov | HOLD (+1,86%) | 4 Nov @ 4.840 | 4 Nov @ 4.930 | 1,0145 | +1,45% |
| 142 | DeepSeek C (alur tetap) | BBCA | 9 Nov | HOLD (−0,47%) | 10 Nov @ 5.325 | 10 Nov @ 5.300 | 0,9913 | −0,87% |
| 143 | DeepSeek C (alur tetap) | BBCA | 10 Nov | HOLD (+0,47%) | 11 Nov @ 5.350 | 11 Nov @ 5.325 | 0,9914 | −0,86% |
| 144 | DeepSeek C (alur tetap) | BBCA | 11 Nov | BUY (+2,82%) | 12 Nov @ 5.325 | 12 Nov @ 5.475 | 1,0241 | +2,41% |
| 145 | DeepSeek C (alur tetap) | BBCA | 12 Nov | HOLD (+0,46%) | 13 Nov @ 5.475 | 13 Nov @ 5.500 | 1,0006 | +0,06% |
| 146 | DeepSeek C (alur tetap) | BBCA | 13 Nov | HOLD (+1,82%) | 16 Nov @ 5.500 | 16 Nov @ 5.600 | 1,0141 | +1,41% |
| 147 | DeepSeek C (alur tetap) | BBCA | 16 Nov | HOLD (−1,79%) | 17 Nov @ 5.575 | 17 Nov @ 5.500 | 0,9826 | −1,74% |
| 148 | DeepSeek C (alur tetap) | BBCA | 19 Nov | HOLD (−1,77%) | 20 Nov @ 5.600 | 20 Nov @ 5.550 | 0,9871 | −1,29% |
| 149 | DeepSeek C (alur tetap) | BBCA | 20 Nov | BUY (+2,25%) | 23 Nov @ 5.475 | 23 Nov @ 5.675 | 1,0324 | +3,24% |
| 150 | DeepSeek C (alur tetap) | BBCA | 24 Nov | HOLD (+0,43%) | 25 Nov @ 5.825 | 25 Nov @ 5.825 | 0,9960 | −0,40% |
| 151 | DeepSeek C (alur tetap) | BBCA | 26 Nov | HOLD (+1,69%) | 27 Nov @ 5.925 | 27 Nov @ 6.000 | 1,0086 | +0,86% |
| 152 | DeepSeek C (alur tetap) | BBRI | 26 Okt | HOLD (−0,34%) | 27 Okt @ 2.860 | 27 Okt @ 2.900 | 1,0099 | +0,99% |
| 153 | DeepSeek C (alur tetap) | BBRI | 27 Okt | HOLD (+0,69%) | 28 Okt @ 2.860 | 28 Okt @ 2.920 | 1,0169 | +1,69% |
| 154 | DeepSeek C (alur tetap) | BBRI | 28 Okt | SELL (−3,77%) | 29 Okt @ 2.940 | 29 Okt @ 2.810 | 0,9520 | −4,80% |
| 155 | DeepSeek C (alur tetap) | BBRI | 29 Okt | HOLD (−0,36%) | 30 Okt @ 2.800 | 30 Okt @ 2.800 | 0,9960 | −0,40% |
| 156 | DeepSeek C (alur tetap) | BBRI | 30 Okt | HOLD (+0,71%) | 2 Nov @ 2.800 | 2 Nov @ 2.820 | 1,0031 | +0,31% |
| 157 | DeepSeek C (alur tetap) | BBRI | 10 Nov | HOLD (+1,42%) | 11 Nov @ 2.850 | 11 Nov @ 2.860 | 0,9995 | −0,05% |
| 158 | DeepSeek C (alur tetap) | BBRI | 11 Nov | BUY (+5,94%) | 12 Nov @ 2.860 | 12 Nov @ 3.030 | 1,0552 | +5,52% |
| 159 | DeepSeek C (alur tetap) | BBRI | 12 Nov | HOLD (+0,99%) | 13 Nov @ 3.030 | 13 Nov @ 3.060 | 1,0059 | +0,59% |
| 160 | DeepSeek C (alur tetap) | BBRI | 13 Nov | HOLD (+1,31%) | 16 Nov @ 3.060 | 16 Nov @ 3.100 | 1,0090 | +0,90% |
| 161 | DeepSeek C (alur tetap) | BBRI | 16 Nov | HOLD (0,00%) | 17 Nov @ 3.100 | 17 Nov @ 3.100 | 0,9960 | −0,40% |
| 162 | DeepSeek C (alur tetap) | BBRI | 17 Nov | HOLD (−1,94%) | 18 Nov @ 3.110 | 18 Nov @ 3.040 | 0,9736 | −2,64% |
| 163 | DeepSeek C (alur tetap) | BBRI | 18 Nov | HOLD (+1,64%) | 19 Nov @ 3.040 | 19 Nov @ 3.090 | 1,0124 | +1,24% |
| 164 | DeepSeek C (alur tetap) | BBRI | 19 Nov | HOLD (−0,32%) | 20 Nov @ 3.060 | 20 Nov @ 3.080 | 1,0025 | +0,25% |
| 165 | DeepSeek C (alur tetap) | BBRI | 20 Nov | HOLD (−0,32%) | 23 Nov @ 3.060 | 23 Nov @ 3.070 | 0,9993 | −0,07% |
| 166 | DeepSeek C (alur tetap) | BMRI | 9 Nov | HOLD (+1,08%) | 10 Nov @ 3.720 | 10 Nov @ 3.750 | 1,0040 | +0,40% |
| 167 | DeepSeek C (alur tetap) | BMRI | 12 Nov | HOLD (0,00%) | 13 Nov @ 3.890 | 13 Nov @ 3.890 | 0,9960 | −0,40% |
| 168 | DeepSeek C (alur tetap) | BMRI | 13 Nov | HOLD (+0,26%) | 16 Nov @ 3.900 | 16 Nov @ 3.900 | 0,9960 | −0,40% |
| 169 | DeepSeek C (alur tetap) | BMRI | 16 Nov | HOLD (+1,03%) | 17 Nov @ 3.900 | 17 Nov @ 3.940 | 1,0062 | +0,62% |
| 170 | DeepSeek C (alur tetap) | BMRI | 17 Nov | HOLD (−0,51%) | 18 Nov @ 3.960 | 18 Nov @ 3.920 | 0,9859 | −1,41% |
| 171 | DeepSeek C (alur tetap) | BMRI | 19 Nov | HOLD (−0,51%) | 20 Nov @ 3.890 | 20 Nov @ 3.890 | 0,9960 | −0,40% |
| 172 | DeepSeek C (alur tetap) | BMRI | 20 Nov | HOLD (−0,26%) | 23 Nov @ 3.850 | 23 Nov @ 3.880 | 1,0038 | +0,38% |
| 173 | DeepSeek C (alur tetap) | BBNI | 26 Okt | SELL (−4,61%) | 27 Okt @ 3.460 | 27 Okt @ 3.310 | 0,9528 | −4,72% |
| 174 | DeepSeek C (alur tetap) | BBNI | 5 Nov | BUY (+2,41%) | 6 Nov @ 3.290 | 6 Nov @ 3.400 | 1,0293 | +2,93% |
| 175 | DeepSeek C (alur tetap) | BBNI | 10 Nov | HOLD (−0,88%) | 11 Nov @ 3.400 | 11 Nov @ 3.370 | 0,9872 | −1,28% |
| 176 | DeepSeek C (alur tetap) | BBNI | 16 Nov | HOLD (+1,11%) | 17 Nov @ 3.600 | 17 Nov @ 3.640 | 1,0071 | +0,71% |
| 177 | DeepSeek C (alur tetap) | BBNI | 17 Nov | HOLD (−1,92%) | 18 Nov @ 3.640 | 18 Nov @ 3.570 | 0,9769 | −2,31% |
| 178 | DeepSeek C (alur tetap) | BBNI | 19 Nov | HOLD (−0,56%) | 20 Nov @ 3.570 | 20 Nov @ 3.560 | 0,9932 | −0,68% |
| 179 | DeepSeek C (alur tetap) | BBNI | 20 Nov | HOLD (−0,56%) | 23 Nov @ 3.550 | 23 Nov @ 3.540 | 0,9932 | −0,68% |
| 180 | DeepSeek C (alur tetap) | BBNI | 26 Nov | HOLD (+0,84%) | 27 Nov @ 3.580 | 27 Nov @ 3.610 | 1,0044 | +0,44% |
| 181 | RSI | BBCA | 26 Okt | HOLD (−0,81%) | 27 Okt @ 4.940 | 27 Okt @ 4.900 | 0,9879 | −1,21% |
| 182 | RSI | BBCA | 27 Okt | BUY (+7,65%) | 28 Okt @ 4.920 | 28 Okt @ 5.275 | 1,0679 | +6,79% |
| 183 | RSI | BBCA | 3 Nov | HOLD (+1,86%) | 4 Nov @ 4.840 | 4 Nov @ 4.930 | 1,0145 | +1,45% |
| 184 | Momentum 5 hari | BBCA | 26 Okt | HOLD (−0,81%) | 27 Okt @ 4.940 | 27 Okt @ 4.900 | 0,9879 | −1,21% |
| 185 | Momentum 5 hari | BBCA | 5 Nov | HOLD (+1,46%) | 6 Nov @ 5.025 | 6 Nov @ 5.200 | 1,0307 | +3,07% |
| 186 | Momentum 5 hari | BBCA | 9 Nov | HOLD (−0,47%) | 10 Nov @ 5.325 | 10 Nov @ 5.300 | 0,9913 | −0,87% |
| 187 | Momentum 5 hari | BBCA | 10 Nov | HOLD (+0,47%) | 11 Nov @ 5.350 | 11 Nov @ 5.325 | 0,9914 | −0,86% |
| 188 | Momentum 5 hari | BBCA | 11 Nov | BUY (+2,82%) | 12 Nov @ 5.325 | 12 Nov @ 5.475 | 1,0241 | +2,41% |
| 189 | Momentum 5 hari | BBCA | 12 Nov | HOLD (+0,46%) | 13 Nov @ 5.475 | 13 Nov @ 5.500 | 1,0006 | +0,06% |
| 190 | Momentum 5 hari | BBCA | 13 Nov | HOLD (+1,82%) | 16 Nov @ 5.500 | 16 Nov @ 5.600 | 1,0141 | +1,41% |
| 191 | Momentum 5 hari | BBCA | 16 Nov | HOLD (−1,79%) | 17 Nov @ 5.575 | 17 Nov @ 5.500 | 0,9826 | −1,74% |
| 192 | Momentum 5 hari | BBCA | 17 Nov | BUY (+4,55%) | 18 Nov @ 5.600 | 18 Nov @ 5.750 | 1,0227 | +2,27% |
| 193 | Momentum 5 hari | BBCA | 18 Nov | HOLD (−1,74%) | 19 Nov @ 5.675 | 19 Nov @ 5.650 | 0,9916 | −0,84% |
| 194 | Momentum 5 hari | BBCA | 19 Nov | HOLD (−1,77%) | 20 Nov @ 5.600 | 20 Nov @ 5.550 | 0,9871 | −1,29% |
| 195 | Momentum 5 hari | BBCA | 24 Nov | HOLD (+0,43%) | 25 Nov @ 5.825 | 25 Nov @ 5.825 | 0,9960 | −0,40% |
| 196 | Momentum 5 hari | BBCA | 26 Nov | HOLD (+1,69%) | 27 Nov @ 5.925 | 27 Nov @ 6.000 | 1,0086 | +0,86% |
| 197 | Momentum 5 hari | BBRI | 26 Okt | HOLD (−0,34%) | 27 Okt @ 2.860 | 27 Okt @ 2.900 | 1,0099 | +0,99% |
| 198 | Momentum 5 hari | BBRI | 27 Okt | HOLD (+0,69%) | 28 Okt @ 2.860 | 28 Okt @ 2.920 | 1,0169 | +1,69% |
| 199 | Momentum 5 hari | BBRI | 28 Okt | SELL (−3,77%) | 29 Okt @ 2.940 | 29 Okt @ 2.810 | 0,9520 | −4,80% |
| 200 | Momentum 5 hari | BBRI | 10 Nov | HOLD (+1,42%) | 11 Nov @ 2.850 | 11 Nov @ 2.860 | 0,9995 | −0,05% |
| 201 | Momentum 5 hari | BBRI | 11 Nov | BUY (+5,94%) | 12 Nov @ 2.860 | 12 Nov @ 3.030 | 1,0552 | +5,52% |
| 202 | Momentum 5 hari | BBRI | 12 Nov | HOLD (+0,99%) | 13 Nov @ 3.030 | 13 Nov @ 3.060 | 1,0059 | +0,59% |
| 203 | Momentum 5 hari | BBRI | 13 Nov | HOLD (+1,31%) | 16 Nov @ 3.060 | 16 Nov @ 3.100 | 1,0090 | +0,90% |
| 204 | Momentum 5 hari | BBRI | 16 Nov | HOLD (0,00%) | 17 Nov @ 3.100 | 17 Nov @ 3.100 | 0,9960 | −0,40% |
| 205 | Momentum 5 hari | BBRI | 17 Nov | HOLD (−1,94%) | 18 Nov @ 3.110 | 18 Nov @ 3.040 | 0,9736 | −2,64% |
| 206 | Momentum 5 hari | BBRI | 18 Nov | HOLD (+1,64%) | 19 Nov @ 3.040 | 19 Nov @ 3.090 | 1,0124 | +1,24% |
| 207 | Momentum 5 hari | BMRI | 26 Okt | HOLD (−1,02%) | 27 Okt @ 3.880 | 27 Okt @ 3.870 | 0,9934 | −0,66% |
| 208 | Momentum 5 hari | BMRI | 27 Okt | HOLD (−0,78%) | 28 Okt @ 3.810 | 28 Okt @ 3.840 | 1,0038 | +0,38% |
| 209 | Momentum 5 hari | BMRI | 28 Okt | SELL (−3,12%) | 29 Okt @ 3.830 | 29 Okt @ 3.720 | 0,9674 | −3,26% |
| 210 | Momentum 5 hari | BMRI | 10 Nov | HOLD (+0,53%) | 11 Nov @ 3.760 | 11 Nov @ 3.770 | 0,9987 | −0,13% |
| 211 | Momentum 5 hari | BMRI | 11 Nov | BUY (+3,18%) | 12 Nov @ 3.770 | 12 Nov @ 3.890 | 1,0277 | +2,77% |
| 212 | Momentum 5 hari | BMRI | 12 Nov | HOLD (0,00%) | 13 Nov @ 3.890 | 13 Nov @ 3.890 | 0,9960 | −0,40% |
| 213 | Momentum 5 hari | BMRI | 13 Nov | HOLD (+0,26%) | 16 Nov @ 3.900 | 16 Nov @ 3.900 | 0,9960 | −0,40% |
| 214 | Momentum 5 hari | BMRI | 16 Nov | HOLD (+1,03%) | 17 Nov @ 3.900 | 17 Nov @ 3.940 | 1,0062 | +0,62% |
| 215 | Momentum 5 hari | BMRI | 17 Nov | HOLD (−0,51%) | 18 Nov @ 3.960 | 18 Nov @ 3.920 | 0,9859 | −1,41% |
| 216 | Momentum 5 hari | BMRI | 18 Nov | HOLD (−0,26%) | 19 Nov @ 3.920 | 19 Nov @ 3.910 | 0,9935 | −0,65% |
| 217 | Momentum 5 hari | BMRI | 25 Nov | HOLD (−0,25%) | 26 Nov @ 4.010 | 26 Nov @ 3.990 | 0,9910 | −0,90% |
| 218 | Momentum 5 hari | BMRI | 26 Nov | HOLD (+0,75%) | 27 Nov @ 3.990 | 27 Nov @ 4.020 | 1,0035 | +0,35% |
| 219 | Momentum 5 hari | BBNI | 26 Okt | SELL (−4,61%) | 27 Okt @ 3.460 | 27 Okt @ 3.310 | 0,9528 | −4,72% |
| 220 | Momentum 5 hari | BBNI | 27 Okt | HOLD (+1,21%) | 28 Okt @ 3.310 | 28 Okt @ 3.350 | 1,0080 | +0,80% |
| 221 | Momentum 5 hari | BBNI | 28 Okt | SELL (−3,28%) | 29 Okt @ 3.390 | 29 Okt @ 3.240 | 0,9519 | −4,81% |
| 222 | Momentum 5 hari | BBNI | 5 Nov | BUY (+2,41%) | 6 Nov @ 3.290 | 6 Nov @ 3.400 | 1,0293 | +2,93% |
| 223 | Momentum 5 hari | BBNI | 9 Nov | HOLD (+0,59%) | 10 Nov @ 3.400 | 10 Nov @ 3.400 | 0,9960 | −0,40% |
| 224 | Momentum 5 hari | BBNI | 10 Nov | HOLD (−0,88%) | 11 Nov @ 3.400 | 11 Nov @ 3.370 | 0,9872 | −1,28% |
| 225 | Momentum 5 hari | BBNI | 11 Nov | BUY (+2,97%) | 12 Nov @ 3.390 | 12 Nov @ 3.470 | 1,0195 | +1,95% |
| 226 | Momentum 5 hari | BBNI | 12 Nov | HOLD (+1,73%) | 13 Nov @ 3.480 | 13 Nov @ 3.530 | 1,0103 | +1,03% |
| 227 | Momentum 5 hari | BBNI | 13 Nov | HOLD (+1,98%) | 16 Nov @ 3.530 | 16 Nov @ 3.600 | 1,0158 | +1,58% |
| 228 | Momentum 5 hari | BBNI | 16 Nov | HOLD (+1,11%) | 17 Nov @ 3.600 | 17 Nov @ 3.640 | 1,0071 | +0,71% |
| 229 | Momentum 5 hari | BBNI | 17 Nov | HOLD (−1,92%) | 18 Nov @ 3.640 | 18 Nov @ 3.570 | 0,9769 | −2,31% |
| 230 | Momentum 5 hari | BBNI | 18 Nov | HOLD (+0,28%) | 19 Nov @ 3.570 | 19 Nov @ 3.580 | 0,9988 | −0,12% |
| 231 | Momentum 5 hari | BBNI | 19 Nov | HOLD (−0,56%) | 20 Nov @ 3.570 | 20 Nov @ 3.560 | 0,9932 | −0,68% |
| 232 | Selalu BUY | BBCA | 26 Okt | HOLD (−0,81%) | 27 Okt @ 4.940 | 27 Okt @ 4.900 | 0,9879 | −1,21% |
| 233 | Selalu BUY | BBCA | 27 Okt | BUY (+7,65%) | 28 Okt @ 4.920 | 28 Okt @ 5.275 | 1,0679 | +6,79% |
| 234 | Selalu BUY | BBCA | 28 Okt | SELL (−6,35%) | 29 Okt @ 5.275 | 29 Okt @ 4.940 | 0,9328 | −6,72% |
| 235 | Selalu BUY | BBCA | 29 Okt | HOLD (+0,81%) | 30 Okt @ 4.900 | 30 Okt @ 4.980 | 1,0123 | +1,23% |
| 236 | Selalu BUY | BBCA | 30 Okt | HOLD (0,00%) | 2 Nov @ 5.025 | 2 Nov @ 4.980 | 0,9871 | −1,29% |
| 237 | Selalu BUY | BBCA | 2 Nov | SELL (−2,81%) | 3 Nov @ 5.050 | 3 Nov @ 4.840 | 0,9546 | −4,54% |
| 238 | Selalu BUY | BBCA | 3 Nov | HOLD (+1,86%) | 4 Nov @ 4.840 | 4 Nov @ 4.930 | 1,0145 | +1,45% |
| 239 | Selalu BUY | BBCA | 4 Nov | BUY (+3,96%) | 5 Nov @ 5.050 | 5 Nov @ 5.125 | 1,0108 | +1,08% |
| 240 | Selalu BUY | BBCA | 5 Nov | HOLD (+1,46%) | 6 Nov @ 5.025 | 6 Nov @ 5.200 | 1,0307 | +3,07% |
| 241 | Selalu BUY | BBCA | 9 Nov | HOLD (−0,47%) | 10 Nov @ 5.325 | 10 Nov @ 5.300 | 0,9913 | −0,87% |
| 242 | Selalu BUY | BBCA | 10 Nov | HOLD (+0,47%) | 11 Nov @ 5.350 | 11 Nov @ 5.325 | 0,9914 | −0,86% |
| 243 | Selalu BUY | BBCA | 11 Nov | BUY (+2,82%) | 12 Nov @ 5.325 | 12 Nov @ 5.475 | 1,0241 | +2,41% |
| 244 | Selalu BUY | BBCA | 12 Nov | HOLD (+0,46%) | 13 Nov @ 5.475 | 13 Nov @ 5.500 | 1,0006 | +0,06% |
| 245 | Selalu BUY | BBCA | 13 Nov | HOLD (+1,82%) | 16 Nov @ 5.500 | 16 Nov @ 5.600 | 1,0141 | +1,41% |
| 246 | Selalu BUY | BBCA | 16 Nov | HOLD (−1,79%) | 17 Nov @ 5.575 | 17 Nov @ 5.500 | 0,9826 | −1,74% |
| 247 | Selalu BUY | BBCA | 17 Nov | BUY (+4,55%) | 18 Nov @ 5.600 | 18 Nov @ 5.750 | 1,0227 | +2,27% |
| 248 | Selalu BUY | BBCA | 18 Nov | HOLD (−1,74%) | 19 Nov @ 5.675 | 19 Nov @ 5.650 | 0,9916 | −0,84% |
| 249 | Selalu BUY | BBCA | 19 Nov | HOLD (−1,77%) | 20 Nov @ 5.600 | 20 Nov @ 5.550 | 0,9871 | −1,29% |
| 250 | Selalu BUY | BBCA | 20 Nov | BUY (+2,25%) | 23 Nov @ 5.475 | 23 Nov @ 5.675 | 1,0324 | +3,24% |
| 251 | Selalu BUY | BBCA | 23 Nov | BUY (+2,20%) | 24 Nov @ 5.775 | 24 Nov @ 5.800 | 1,0003 | +0,03% |
| 252 | Selalu BUY | BBCA | 24 Nov | HOLD (+0,43%) | 25 Nov @ 5.825 | 25 Nov @ 5.825 | 0,9960 | −0,40% |
| 253 | Selalu BUY | BBCA | 25 Nov | HOLD (+1,29%) | 26 Nov @ 5.825 | 26 Nov @ 5.900 | 1,0088 | +0,88% |
| 254 | Selalu BUY | BBCA | 26 Nov | HOLD (+1,69%) | 27 Nov @ 5.925 | 27 Nov @ 6.000 | 1,0086 | +0,86% |
| 255 | Selalu BUY | BBRI | 26 Okt | HOLD (−0,34%) | 27 Okt @ 2.860 | 27 Okt @ 2.900 | 1,0099 | +0,99% |
| 256 | Selalu BUY | BBRI | 27 Okt | HOLD (+0,69%) | 28 Okt @ 2.860 | 28 Okt @ 2.920 | 1,0169 | +1,69% |
| 257 | Selalu BUY | BBRI | 28 Okt | SELL (−3,77%) | 29 Okt @ 2.940 | 29 Okt @ 2.810 | 0,9520 | −4,80% |
| 258 | Selalu BUY | BBRI | 29 Okt | HOLD (−0,36%) | 30 Okt @ 2.800 | 30 Okt @ 2.800 | 0,9960 | −0,40% |
| 259 | Selalu BUY | BBRI | 30 Okt | HOLD (+0,71%) | 2 Nov @ 2.800 | 2 Nov @ 2.820 | 1,0031 | +0,31% |
| 260 | Selalu BUY | BBRI | 2 Nov | SELL (−5,67%) | 3 Nov @ 2.840 | 3 Nov @ 2.660 | 0,9329 | −6,71% |
| 261 | Selalu BUY | BBRI | 3 Nov | HOLD (+1,13%) | 4 Nov @ 2.660 | 4 Nov @ 2.690 | 1,0072 | +0,72% |
| 262 | Selalu BUY | BBRI | 4 Nov | HOLD (+0,74%) | 5 Nov @ 2.760 | 5 Nov @ 2.710 | 0,9780 | −2,20% |
| 263 | Selalu BUY | BBRI | 5 Nov | BUY (+3,69%) | 6 Nov @ 2.710 | 6 Nov @ 2.810 | 1,0328 | +3,28% |
| 264 | Selalu BUY | BBRI | 9 Nov | HOLD (0,00%) | 10 Nov @ 2.830 | 10 Nov @ 2.820 | 0,9925 | −0,75% |
| 265 | Selalu BUY | BBRI | 10 Nov | HOLD (+1,42%) | 11 Nov @ 2.850 | 11 Nov @ 2.860 | 0,9995 | −0,05% |
| 266 | Selalu BUY | BBRI | 11 Nov | BUY (+5,94%) | 12 Nov @ 2.860 | 12 Nov @ 3.030 | 1,0552 | +5,52% |
| 267 | Selalu BUY | BBRI | 12 Nov | HOLD (+0,99%) | 13 Nov @ 3.030 | 13 Nov @ 3.060 | 1,0059 | +0,59% |
| 268 | Selalu BUY | BBRI | 13 Nov | HOLD (+1,31%) | 16 Nov @ 3.060 | 16 Nov @ 3.100 | 1,0090 | +0,90% |
| 269 | Selalu BUY | BBRI | 16 Nov | HOLD (0,00%) | 17 Nov @ 3.100 | 17 Nov @ 3.100 | 0,9960 | −0,40% |
| 270 | Selalu BUY | BBRI | 17 Nov | HOLD (−1,94%) | 18 Nov @ 3.110 | 18 Nov @ 3.040 | 0,9736 | −2,64% |
| 271 | Selalu BUY | BBRI | 18 Nov | HOLD (+1,64%) | 19 Nov @ 3.040 | 19 Nov @ 3.090 | 1,0124 | +1,24% |
| 272 | Selalu BUY | BBRI | 19 Nov | HOLD (−0,32%) | 20 Nov @ 3.060 | 20 Nov @ 3.080 | 1,0025 | +0,25% |
| 273 | Selalu BUY | BBRI | 20 Nov | HOLD (−0,32%) | 23 Nov @ 3.060 | 23 Nov @ 3.070 | 0,9993 | −0,07% |
| 274 | Selalu BUY | BBRI | 23 Nov | HOLD (+0,98%) | 24 Nov @ 3.110 | 24 Nov @ 3.100 | 0,9928 | −0,72% |
| 275 | Selalu BUY | BBRI | 24 Nov | HOLD (−0,97%) | 25 Nov @ 3.070 | 25 Nov @ 3.070 | 0,9960 | −0,40% |
| 276 | Selalu BUY | BBRI | 25 Nov | HOLD (+0,33%) | 26 Nov @ 3.060 | 26 Nov @ 3.080 | 1,0025 | +0,25% |
| 277 | Selalu BUY | BBRI | 26 Nov | HOLD (+0,65%) | 27 Nov @ 3.080 | 27 Nov @ 3.100 | 1,0025 | +0,25% |
| 278 | Selalu BUY | BMRI | 26 Okt | HOLD (−1,02%) | 27 Okt @ 3.880 | 27 Okt @ 3.870 | 0,9934 | −0,66% |
| 279 | Selalu BUY | BMRI | 27 Okt | HOLD (−0,78%) | 28 Okt @ 3.810 | 28 Okt @ 3.840 | 1,0038 | +0,38% |
| 280 | Selalu BUY | BMRI | 28 Okt | SELL (−3,12%) | 29 Okt @ 3.830 | 29 Okt @ 3.720 | 0,9674 | −3,26% |
| 281 | Selalu BUY | BMRI | 29 Okt | HOLD (0,00%) | 30 Okt @ 3.710 | 30 Okt @ 3.720 | 0,9987 | −0,13% |
| 282 | Selalu BUY | BMRI | 30 Okt | HOLD (−0,54%) | 2 Nov @ 3.720 | 2 Nov @ 3.700 | 0,9907 | −0,93% |
| 283 | Selalu BUY | BMRI | 2 Nov | SELL (−2,97%) | 3 Nov @ 3.710 | 3 Nov @ 3.590 | 0,9638 | −3,62% |
| 284 | Selalu BUY | BMRI | 3 Nov | HOLD (+0,28%) | 4 Nov @ 3.570 | 4 Nov @ 3.600 | 1,0044 | +0,44% |
| 285 | Selalu BUY | BMRI | 4 Nov | HOLD (+0,28%) | 5 Nov @ 3.670 | 5 Nov @ 3.610 | 0,9797 | −2,03% |
| 286 | Selalu BUY | BMRI | 5 Nov | BUY (+2,49%) | 6 Nov @ 3.580 | 6 Nov @ 3.700 | 1,0294 | +2,94% |
| 287 | Selalu BUY | BMRI | 9 Nov | HOLD (+1,08%) | 10 Nov @ 3.720 | 10 Nov @ 3.750 | 1,0040 | +0,40% |
| 288 | Selalu BUY | BMRI | 10 Nov | HOLD (+0,53%) | 11 Nov @ 3.760 | 11 Nov @ 3.770 | 0,9987 | −0,13% |
| 289 | Selalu BUY | BMRI | 11 Nov | BUY (+3,18%) | 12 Nov @ 3.770 | 12 Nov @ 3.890 | 1,0277 | +2,77% |
| 290 | Selalu BUY | BMRI | 12 Nov | HOLD (0,00%) | 13 Nov @ 3.890 | 13 Nov @ 3.890 | 0,9960 | −0,40% |
| 291 | Selalu BUY | BMRI | 13 Nov | HOLD (+0,26%) | 16 Nov @ 3.900 | 16 Nov @ 3.900 | 0,9960 | −0,40% |
| 292 | Selalu BUY | BMRI | 16 Nov | HOLD (+1,03%) | 17 Nov @ 3.900 | 17 Nov @ 3.940 | 1,0062 | +0,62% |
| 293 | Selalu BUY | BMRI | 17 Nov | HOLD (−0,51%) | 18 Nov @ 3.960 | 18 Nov @ 3.920 | 0,9859 | −1,41% |
| 294 | Selalu BUY | BMRI | 18 Nov | HOLD (−0,26%) | 19 Nov @ 3.920 | 19 Nov @ 3.910 | 0,9935 | −0,65% |
| 295 | Selalu BUY | BMRI | 19 Nov | HOLD (−0,51%) | 20 Nov @ 3.890 | 20 Nov @ 3.890 | 0,9960 | −0,40% |
| 296 | Selalu BUY | BMRI | 20 Nov | HOLD (−0,26%) | 23 Nov @ 3.850 | 23 Nov @ 3.880 | 1,0038 | +0,38% |
| 297 | Selalu BUY | BMRI | 23 Nov | BUY (+2,84%) | 24 Nov @ 3.940 | 24 Nov @ 3.990 | 1,0086 | +0,86% |
| 298 | Selalu BUY | BMRI | 24 Nov | HOLD (+0,25%) | 25 Nov @ 3.990 | 25 Nov @ 4.000 | 0,9985 | −0,15% |
| 299 | Selalu BUY | BMRI | 25 Nov | HOLD (−0,25%) | 26 Nov @ 4.010 | 26 Nov @ 3.990 | 0,9910 | −0,90% |
| 300 | Selalu BUY | BMRI | 26 Nov | HOLD (+0,75%) | 27 Nov @ 3.990 | 27 Nov @ 4.020 | 1,0035 | +0,35% |
| 301 | Selalu BUY | BBNI | 26 Okt | SELL (−4,61%) | 27 Okt @ 3.460 | 27 Okt @ 3.310 | 0,9528 | −4,72% |
| 302 | Selalu BUY | BBNI | 27 Okt | HOLD (+1,21%) | 28 Okt @ 3.310 | 28 Okt @ 3.350 | 1,0080 | +0,80% |
| 303 | Selalu BUY | BBNI | 28 Okt | SELL (−3,28%) | 29 Okt @ 3.390 | 29 Okt @ 3.240 | 0,9519 | −4,81% |
| 304 | Selalu BUY | BBNI | 29 Okt | BUY (+2,47%) | 30 Okt @ 3.250 | 30 Okt @ 3.320 | 1,0175 | +1,75% |
| 305 | Selalu BUY | BBNI | 30 Okt | HOLD (−0,90%) | 2 Nov @ 3.340 | 2 Nov @ 3.290 | 0,9811 | −1,89% |
| 306 | Selalu BUY | BBNI | 2 Nov | SELL (−2,74%) | 3 Nov @ 3.320 | 3 Nov @ 3.200 | 0,9600 | −4,00% |
| 307 | Selalu BUY | BBNI | 3 Nov | HOLD (−0,94%) | 4 Nov @ 3.190 | 4 Nov @ 3.170 | 0,9898 | −1,02% |
| 308 | Selalu BUY | BBNI | 4 Nov | BUY (+4,73%) | 5 Nov @ 3.250 | 5 Nov @ 3.320 | 1,0175 | +1,75% |
| 309 | Selalu BUY | BBNI | 5 Nov | BUY (+2,41%) | 6 Nov @ 3.290 | 6 Nov @ 3.400 | 1,0293 | +2,93% |
| 310 | Selalu BUY | BBNI | 9 Nov | HOLD (+0,59%) | 10 Nov @ 3.400 | 10 Nov @ 3.400 | 0,9960 | −0,40% |
| 311 | Selalu BUY | BBNI | 10 Nov | HOLD (−0,88%) | 11 Nov @ 3.400 | 11 Nov @ 3.370 | 0,9872 | −1,28% |
| 312 | Selalu BUY | BBNI | 11 Nov | BUY (+2,97%) | 12 Nov @ 3.390 | 12 Nov @ 3.470 | 1,0195 | +1,95% |
| 313 | Selalu BUY | BBNI | 12 Nov | HOLD (+1,73%) | 13 Nov @ 3.480 | 13 Nov @ 3.530 | 1,0103 | +1,03% |
| 314 | Selalu BUY | BBNI | 13 Nov | HOLD (+1,98%) | 16 Nov @ 3.530 | 16 Nov @ 3.600 | 1,0158 | +1,58% |
| 315 | Selalu BUY | BBNI | 16 Nov | HOLD (+1,11%) | 17 Nov @ 3.600 | 17 Nov @ 3.640 | 1,0071 | +0,71% |
| 316 | Selalu BUY | BBNI | 17 Nov | HOLD (−1,92%) | 18 Nov @ 3.640 | 18 Nov @ 3.570 | 0,9769 | −2,31% |
| 317 | Selalu BUY | BBNI | 18 Nov | HOLD (+0,28%) | 19 Nov @ 3.570 | 19 Nov @ 3.580 | 0,9988 | −0,12% |
| 318 | Selalu BUY | BBNI | 19 Nov | HOLD (−0,56%) | 20 Nov @ 3.570 | 20 Nov @ 3.560 | 0,9932 | −0,68% |
| 319 | Selalu BUY | BBNI | 20 Nov | HOLD (−0,56%) | 23 Nov @ 3.550 | 23 Nov @ 3.540 | 0,9932 | −0,68% |
| 320 | Selalu BUY | BBNI | 23 Nov | HOLD (+0,85%) | 24 Nov @ 3.580 | 24 Nov @ 3.570 | 0,9932 | −0,68% |
| 321 | Selalu BUY | BBNI | 24 Nov | HOLD (+0,28%) | 25 Nov @ 3.570 | 25 Nov @ 3.580 | 0,9988 | −0,12% |
| 322 | Selalu BUY | BBNI | 25 Nov | HOLD (0,00%) | 26 Nov @ 3.580 | 26 Nov @ 3.580 | 0,9960 | −0,40% |
| 323 | Selalu BUY | BBNI | 26 Nov | HOLD (+0,84%) | 27 Nov @ 3.580 | 27 Nov @ 3.610 | 1,0044 | +0,44% |

## Simulasi 1, horizon T+2

Beli di harga buka T+1, jual di harga tutup T+2.

| No | Strategi | Bank | Sinyal | Label T+2 (return T ke T+2) | Beli (harga buka) | Jual (harga tutup) | Faktor | Return |
|---:|---|---|---|---|---|---|---:|---:|
| 1 | Claude A (agen + berita) | BBCA | 4 Nov | BUY (+5,48%) | 5 Nov @ 5.050 | 6 Nov @ 5.200 | 1,0256 | +2,56% |
| 2 | Claude A (agen + berita) | BBCA | 9 Nov | HOLD (0,00%) | 10 Nov @ 5.325 | 11 Nov @ 5.325 | 0,9960 | −0,40% |
| 3 | Claude A (agen + berita) | BBCA | 11 Nov | BUY (+3,29%) | 12 Nov @ 5.325 | 13 Nov @ 5.500 | 1,0287 | +2,87% |
| 4 | Claude A (agen + berita) | BBCA | 13 Nov | HOLD (0,00%) | 16 Nov @ 5.500 | 17 Nov @ 5.500 | 0,9960 | −0,40% |
| 5 | Claude A (agen + berita) | BBCA | 17 Nov | BUY (+2,73%) | 18 Nov @ 5.600 | 19 Nov @ 5.650 | 1,0049 | +0,49% |
| 6 | Claude A (agen + berita) | BBCA | 20 Nov | BUY (+4,50%) | 23 Nov @ 5.475 | 24 Nov @ 5.800 | 1,0551 | +5,51% |
| 7 | Claude A (agen + berita) | BBRI | 4 Nov | BUY (+4,46%) | 5 Nov @ 2.760 | 6 Nov @ 2.810 | 1,0140 | +1,40% |
| 8 | Claude A (agen + berita) | BBRI | 12 Nov | BUY (+2,31%) | 13 Nov @ 3.030 | 16 Nov @ 3.100 | 1,0190 | +1,90% |
| 9 | Claude A (agen + berita) | BBRI | 16 Nov | HOLD (−1,94%) | 17 Nov @ 3.100 | 18 Nov @ 3.040 | 0,9767 | −2,33% |
| 10 | Claude A (agen + berita) | BBRI | 19 Nov | HOLD (−0,65%) | 20 Nov @ 3.060 | 23 Nov @ 3.070 | 0,9993 | −0,07% |
| 11 | Claude A (agen + berita) | BMRI | 26 Okt | HOLD (−1,79%) | 27 Okt @ 3.880 | 28 Okt @ 3.840 | 0,9857 | −1,43% |
| 12 | Claude A (agen + berita) | BMRI | 10 Nov | BUY (+3,73%) | 11 Nov @ 3.760 | 12 Nov @ 3.890 | 1,0304 | +3,04% |
| 13 | Claude A (agen + berita) | BMRI | 12 Nov | HOLD (+0,26%) | 13 Nov @ 3.890 | 16 Nov @ 3.900 | 0,9986 | −0,14% |
| 14 | Claude A (agen + berita) | BMRI | 16 Nov | HOLD (+0,51%) | 17 Nov @ 3.900 | 18 Nov @ 3.920 | 1,0011 | +0,11% |
| 15 | Claude A (agen + berita) | BMRI | 19 Nov | HOLD (−0,77%) | 20 Nov @ 3.890 | 23 Nov @ 3.880 | 0,9934 | −0,66% |
| 16 | Claude A (agen + berita) | BBNI | 26 Okt | SELL (−3,46%) | 27 Okt @ 3.460 | 28 Okt @ 3.350 | 0,9643 | −3,57% |
| 17 | Claude A (agen + berita) | BBNI | 9 Nov | HOLD (−0,30%) | 10 Nov @ 3.400 | 11 Nov @ 3.370 | 0,9872 | −1,28% |
| 18 | Claude A (agen + berita) | BBNI | 12 Nov | BUY (+3,75%) | 13 Nov @ 3.480 | 16 Nov @ 3.600 | 1,0304 | +3,04% |
| 19 | Claude A (agen + berita) | BBNI | 16 Nov | HOLD (−0,83%) | 17 Nov @ 3.600 | 18 Nov @ 3.570 | 0,9877 | −1,23% |
| 20 | Claude A (agen + berita) | BBNI | 18 Nov | HOLD (−0,28%) | 19 Nov @ 3.570 | 20 Nov @ 3.560 | 0,9932 | −0,68% |
| 21 | Claude A (agen + berita) | BBNI | 20 Nov | HOLD (+0,28%) | 23 Nov @ 3.550 | 24 Nov @ 3.570 | 1,0016 | +0,16% |
| 22 | DeepSeek A (agen + berita) | BBCA | 26 Okt | BUY (+6,78%) | 27 Okt @ 4.940 | 28 Okt @ 5.275 | 1,0635 | +6,35% |
| 23 | DeepSeek A (agen + berita) | BBCA | 3 Nov | BUY (+5,89%) | 4 Nov @ 4.840 | 5 Nov @ 5.125 | 1,0547 | +5,47% |
| 24 | DeepSeek A (agen + berita) | BBCA | 9 Nov | HOLD (0,00%) | 10 Nov @ 5.325 | 11 Nov @ 5.325 | 0,9960 | −0,40% |
| 25 | DeepSeek A (agen + berita) | BBCA | 11 Nov | BUY (+3,29%) | 12 Nov @ 5.325 | 13 Nov @ 5.500 | 1,0287 | +2,87% |
| 26 | DeepSeek A (agen + berita) | BBCA | 13 Nov | HOLD (0,00%) | 16 Nov @ 5.500 | 17 Nov @ 5.500 | 0,9960 | −0,40% |
| 27 | DeepSeek A (agen + berita) | BBCA | 17 Nov | BUY (+2,73%) | 18 Nov @ 5.600 | 19 Nov @ 5.650 | 1,0049 | +0,49% |
| 28 | DeepSeek A (agen + berita) | BBCA | 20 Nov | BUY (+4,50%) | 23 Nov @ 5.475 | 24 Nov @ 5.800 | 1,0551 | +5,51% |
| 29 | DeepSeek A (agen + berita) | BBRI | 12 Nov | BUY (+2,31%) | 13 Nov @ 3.030 | 16 Nov @ 3.100 | 1,0190 | +1,90% |
| 30 | DeepSeek A (agen + berita) | BBRI | 16 Nov | HOLD (−1,94%) | 17 Nov @ 3.100 | 18 Nov @ 3.040 | 0,9767 | −2,33% |
| 31 | DeepSeek A (agen + berita) | BBRI | 19 Nov | HOLD (−0,65%) | 20 Nov @ 3.060 | 23 Nov @ 3.070 | 0,9993 | −0,07% |
| 32 | DeepSeek A (agen + berita) | BMRI | 5 Nov | BUY (+2,77%) | 6 Nov @ 3.580 | 9 Nov @ 3.710 | 1,0322 | +3,22% |
| 33 | DeepSeek A (agen + berita) | BMRI | 12 Nov | HOLD (+0,26%) | 13 Nov @ 3.890 | 16 Nov @ 3.900 | 0,9986 | −0,14% |
| 34 | DeepSeek A (agen + berita) | BMRI | 16 Nov | HOLD (+0,51%) | 17 Nov @ 3.900 | 18 Nov @ 3.920 | 1,0011 | +0,11% |
| 35 | DeepSeek A (agen + berita) | BMRI | 19 Nov | HOLD (−0,77%) | 20 Nov @ 3.890 | 23 Nov @ 3.880 | 0,9934 | −0,66% |
| 36 | DeepSeek A (agen + berita) | BBNI | 5 Nov | HOLD (+1,81%) | 6 Nov @ 3.290 | 9 Nov @ 3.380 | 1,0233 | +2,33% |
| 37 | DeepSeek A (agen + berita) | BBNI | 10 Nov | BUY (+2,06%) | 11 Nov @ 3.400 | 12 Nov @ 3.470 | 1,0165 | +1,65% |
| 38 | DeepSeek A (agen + berita) | BBNI | 16 Nov | HOLD (−0,83%) | 17 Nov @ 3.600 | 18 Nov @ 3.570 | 0,9877 | −1,23% |
| 39 | DeepSeek A (agen + berita) | BBNI | 18 Nov | HOLD (−0,28%) | 19 Nov @ 3.570 | 20 Nov @ 3.560 | 0,9932 | −0,68% |
| 40 | DeepSeek A (agen + berita) | BBNI | 20 Nov | HOLD (+0,28%) | 23 Nov @ 3.550 | 24 Nov @ 3.570 | 1,0016 | +0,16% |
| 41 | Claude B (agen tanpa berita) | BBCA | 11 Nov | BUY (+3,29%) | 12 Nov @ 5.325 | 13 Nov @ 5.500 | 1,0287 | +2,87% |
| 42 | Claude B (agen tanpa berita) | BBCA | 13 Nov | HOLD (0,00%) | 16 Nov @ 5.500 | 17 Nov @ 5.500 | 0,9960 | −0,40% |
| 43 | Claude B (agen tanpa berita) | BBCA | 17 Nov | BUY (+2,73%) | 18 Nov @ 5.600 | 19 Nov @ 5.650 | 1,0049 | +0,49% |
| 44 | Claude B (agen tanpa berita) | BBRI | 12 Nov | BUY (+2,31%) | 13 Nov @ 3.030 | 16 Nov @ 3.100 | 1,0190 | +1,90% |
| 45 | Claude B (agen tanpa berita) | BBRI | 16 Nov | HOLD (−1,94%) | 17 Nov @ 3.100 | 18 Nov @ 3.040 | 0,9767 | −2,33% |
| 46 | Claude B (agen tanpa berita) | BBRI | 18 Nov | HOLD (+1,32%) | 19 Nov @ 3.040 | 20 Nov @ 3.080 | 1,0091 | +0,91% |
| 47 | Claude B (agen tanpa berita) | BBRI | 20 Nov | HOLD (+0,65%) | 23 Nov @ 3.060 | 24 Nov @ 3.100 | 1,0090 | +0,90% |
| 48 | Claude B (agen tanpa berita) | BMRI | 16 Nov | HOLD (+0,51%) | 17 Nov @ 3.900 | 18 Nov @ 3.920 | 1,0011 | +0,11% |
| 49 | Claude B (agen tanpa berita) | BMRI | 19 Nov | HOLD (−0,77%) | 20 Nov @ 3.890 | 23 Nov @ 3.880 | 0,9934 | −0,66% |
| 50 | Claude B (agen tanpa berita) | BBNI | 9 Nov | HOLD (−0,30%) | 10 Nov @ 3.400 | 11 Nov @ 3.370 | 0,9872 | −1,28% |
| 51 | Claude B (agen tanpa berita) | BBNI | 12 Nov | BUY (+3,75%) | 13 Nov @ 3.480 | 16 Nov @ 3.600 | 1,0304 | +3,04% |
| 52 | Claude B (agen tanpa berita) | BBNI | 16 Nov | HOLD (−0,83%) | 17 Nov @ 3.600 | 18 Nov @ 3.570 | 0,9877 | −1,23% |
| 53 | Claude B (agen tanpa berita) | BBNI | 18 Nov | HOLD (−0,28%) | 19 Nov @ 3.570 | 20 Nov @ 3.560 | 0,9932 | −0,68% |
| 54 | Claude B (agen tanpa berita) | BBNI | 20 Nov | HOLD (+0,28%) | 23 Nov @ 3.550 | 24 Nov @ 3.570 | 1,0016 | +0,16% |
| 55 | DeepSeek B (agen tanpa berita) | BBCA | 26 Okt | BUY (+6,78%) | 27 Okt @ 4.940 | 28 Okt @ 5.275 | 1,0635 | +6,35% |
| 56 | DeepSeek B (agen tanpa berita) | BBCA | 3 Nov | BUY (+5,89%) | 4 Nov @ 4.840 | 5 Nov @ 5.125 | 1,0547 | +5,47% |
| 57 | DeepSeek B (agen tanpa berita) | BBCA | 13 Nov | HOLD (0,00%) | 16 Nov @ 5.500 | 17 Nov @ 5.500 | 0,9960 | −0,40% |
| 58 | DeepSeek B (agen tanpa berita) | BBCA | 17 Nov | BUY (+2,73%) | 18 Nov @ 5.600 | 19 Nov @ 5.650 | 1,0049 | +0,49% |
| 59 | DeepSeek B (agen tanpa berita) | BBRI | 12 Nov | BUY (+2,31%) | 13 Nov @ 3.030 | 16 Nov @ 3.100 | 1,0190 | +1,90% |
| 60 | DeepSeek B (agen tanpa berita) | BBRI | 16 Nov | HOLD (−1,94%) | 17 Nov @ 3.100 | 18 Nov @ 3.040 | 0,9767 | −2,33% |
| 61 | DeepSeek B (agen tanpa berita) | BBRI | 18 Nov | HOLD (+1,32%) | 19 Nov @ 3.040 | 20 Nov @ 3.080 | 1,0091 | +0,91% |
| 62 | DeepSeek B (agen tanpa berita) | BBRI | 20 Nov | HOLD (+0,65%) | 23 Nov @ 3.060 | 24 Nov @ 3.100 | 1,0090 | +0,90% |
| 63 | DeepSeek B (agen tanpa berita) | BMRI | 12 Nov | HOLD (+0,26%) | 13 Nov @ 3.890 | 16 Nov @ 3.900 | 0,9986 | −0,14% |
| 64 | DeepSeek B (agen tanpa berita) | BMRI | 17 Nov | HOLD (−0,76%) | 18 Nov @ 3.960 | 19 Nov @ 3.910 | 0,9834 | −1,66% |
| 65 | DeepSeek B (agen tanpa berita) | BMRI | 19 Nov | HOLD (−0,77%) | 20 Nov @ 3.890 | 23 Nov @ 3.880 | 0,9934 | −0,66% |
| 66 | DeepSeek B (agen tanpa berita) | BBNI | 5 Nov | HOLD (+1,81%) | 6 Nov @ 3.290 | 9 Nov @ 3.380 | 1,0233 | +2,33% |
| 67 | DeepSeek B (agen tanpa berita) | BBNI | 9 Nov | HOLD (−0,30%) | 10 Nov @ 3.400 | 11 Nov @ 3.370 | 0,9872 | −1,28% |
| 68 | DeepSeek B (agen tanpa berita) | BBNI | 16 Nov | HOLD (−0,83%) | 17 Nov @ 3.600 | 18 Nov @ 3.570 | 0,9877 | −1,23% |
| 69 | DeepSeek B (agen tanpa berita) | BBNI | 19 Nov | HOLD (−1,12%) | 20 Nov @ 3.570 | 23 Nov @ 3.540 | 0,9876 | −1,24% |
| 70 | Claude C (alur tetap) | BBCA | 9 Nov | HOLD (0,00%) | 10 Nov @ 5.325 | 11 Nov @ 5.325 | 0,9960 | −0,40% |
| 71 | Claude C (alur tetap) | BBCA | 11 Nov | BUY (+3,29%) | 12 Nov @ 5.325 | 13 Nov @ 5.500 | 1,0287 | +2,87% |
| 72 | Claude C (alur tetap) | BBCA | 13 Nov | HOLD (0,00%) | 16 Nov @ 5.500 | 17 Nov @ 5.500 | 0,9960 | −0,40% |
| 73 | Claude C (alur tetap) | BBCA | 17 Nov | BUY (+2,73%) | 18 Nov @ 5.600 | 19 Nov @ 5.650 | 1,0049 | +0,49% |
| 74 | Claude C (alur tetap) | BBCA | 20 Nov | BUY (+4,50%) | 23 Nov @ 5.475 | 24 Nov @ 5.800 | 1,0551 | +5,51% |
| 75 | Claude C (alur tetap) | BBRI | 26 Okt | HOLD (+0,34%) | 27 Okt @ 2.860 | 28 Okt @ 2.920 | 1,0169 | +1,69% |
| 76 | Claude C (alur tetap) | BBRI | 12 Nov | BUY (+2,31%) | 13 Nov @ 3.030 | 16 Nov @ 3.100 | 1,0190 | +1,90% |
| 77 | Claude C (alur tetap) | BBRI | 16 Nov | HOLD (−1,94%) | 17 Nov @ 3.100 | 18 Nov @ 3.040 | 0,9767 | −2,33% |
| 78 | Claude C (alur tetap) | BBRI | 18 Nov | HOLD (+1,32%) | 19 Nov @ 3.040 | 20 Nov @ 3.080 | 1,0091 | +0,91% |
| 79 | Claude C (alur tetap) | BBRI | 20 Nov | HOLD (+0,65%) | 23 Nov @ 3.060 | 24 Nov @ 3.100 | 1,0090 | +0,90% |
| 80 | Claude C (alur tetap) | BMRI | 12 Nov | HOLD (+0,26%) | 13 Nov @ 3.890 | 16 Nov @ 3.900 | 0,9986 | −0,14% |
| 81 | Claude C (alur tetap) | BMRI | 16 Nov | HOLD (+0,51%) | 17 Nov @ 3.900 | 18 Nov @ 3.920 | 1,0011 | +0,11% |
| 82 | Claude C (alur tetap) | BMRI | 19 Nov | HOLD (−0,77%) | 20 Nov @ 3.890 | 23 Nov @ 3.880 | 0,9934 | −0,66% |
| 83 | Claude C (alur tetap) | BBNI | 9 Nov | HOLD (−0,30%) | 10 Nov @ 3.400 | 11 Nov @ 3.370 | 0,9872 | −1,28% |
| 84 | Claude C (alur tetap) | BBNI | 12 Nov | BUY (+3,75%) | 13 Nov @ 3.480 | 16 Nov @ 3.600 | 1,0304 | +3,04% |
| 85 | Claude C (alur tetap) | BBNI | 16 Nov | HOLD (−0,83%) | 17 Nov @ 3.600 | 18 Nov @ 3.570 | 0,9877 | −1,23% |
| 86 | Claude C (alur tetap) | BBNI | 18 Nov | HOLD (−0,28%) | 19 Nov @ 3.570 | 20 Nov @ 3.560 | 0,9932 | −0,68% |
| 87 | Claude C (alur tetap) | BBNI | 20 Nov | HOLD (+0,28%) | 23 Nov @ 3.550 | 24 Nov @ 3.570 | 1,0016 | +0,16% |
| 88 | DeepSeek C (alur tetap) | BBCA | 26 Okt | BUY (+6,78%) | 27 Okt @ 4.940 | 28 Okt @ 5.275 | 1,0635 | +6,35% |
| 89 | DeepSeek C (alur tetap) | BBCA | 28 Okt | SELL (−5,59%) | 29 Okt @ 5.275 | 30 Okt @ 4.980 | 0,9403 | −5,97% |
| 90 | DeepSeek C (alur tetap) | BBCA | 3 Nov | BUY (+5,89%) | 4 Nov @ 4.840 | 5 Nov @ 5.125 | 1,0547 | +5,47% |
| 91 | DeepSeek C (alur tetap) | BBCA | 9 Nov | HOLD (0,00%) | 10 Nov @ 5.325 | 11 Nov @ 5.325 | 0,9960 | −0,40% |
| 92 | DeepSeek C (alur tetap) | BBCA | 11 Nov | BUY (+3,29%) | 12 Nov @ 5.325 | 13 Nov @ 5.500 | 1,0287 | +2,87% |
| 93 | DeepSeek C (alur tetap) | BBCA | 13 Nov | HOLD (0,00%) | 16 Nov @ 5.500 | 17 Nov @ 5.500 | 0,9960 | −0,40% |
| 94 | DeepSeek C (alur tetap) | BBCA | 19 Nov | HOLD (+0,44%) | 20 Nov @ 5.600 | 23 Nov @ 5.675 | 1,0093 | +0,93% |
| 95 | DeepSeek C (alur tetap) | BBCA | 24 Nov | HOLD (+1,72%) | 25 Nov @ 5.825 | 26 Nov @ 5.900 | 1,0088 | +0,88% |
| 96 | DeepSeek C (alur tetap) | BBRI | 26 Okt | HOLD (+0,34%) | 27 Okt @ 2.860 | 28 Okt @ 2.920 | 1,0169 | +1,69% |
| 97 | DeepSeek C (alur tetap) | BBRI | 28 Okt | SELL (−4,11%) | 29 Okt @ 2.940 | 30 Okt @ 2.800 | 0,9486 | −5,14% |
| 98 | DeepSeek C (alur tetap) | BBRI | 30 Okt | SELL (−5,00%) | 2 Nov @ 2.800 | 3 Nov @ 2.660 | 0,9462 | −5,38% |
| 99 | DeepSeek C (alur tetap) | BBRI | 10 Nov | BUY (+7,45%) | 11 Nov @ 2.850 | 12 Nov @ 3.030 | 1,0589 | +5,89% |
| 100 | DeepSeek C (alur tetap) | BBRI | 12 Nov | BUY (+2,31%) | 13 Nov @ 3.030 | 16 Nov @ 3.100 | 1,0190 | +1,90% |
| 101 | DeepSeek C (alur tetap) | BBRI | 16 Nov | HOLD (−1,94%) | 17 Nov @ 3.100 | 18 Nov @ 3.040 | 0,9767 | −2,33% |
| 102 | DeepSeek C (alur tetap) | BBRI | 18 Nov | HOLD (+1,32%) | 19 Nov @ 3.040 | 20 Nov @ 3.080 | 1,0091 | +0,91% |
| 103 | DeepSeek C (alur tetap) | BBRI | 20 Nov | HOLD (+0,65%) | 23 Nov @ 3.060 | 24 Nov @ 3.100 | 1,0090 | +0,90% |
| 104 | DeepSeek C (alur tetap) | BMRI | 9 Nov | HOLD (+1,62%) | 10 Nov @ 3.720 | 11 Nov @ 3.770 | 1,0094 | +0,94% |
| 105 | DeepSeek C (alur tetap) | BMRI | 12 Nov | HOLD (+0,26%) | 13 Nov @ 3.890 | 16 Nov @ 3.900 | 0,9986 | −0,14% |
| 106 | DeepSeek C (alur tetap) | BMRI | 16 Nov | HOLD (+0,51%) | 17 Nov @ 3.900 | 18 Nov @ 3.920 | 1,0011 | +0,11% |
| 107 | DeepSeek C (alur tetap) | BMRI | 19 Nov | HOLD (−0,77%) | 20 Nov @ 3.890 | 23 Nov @ 3.880 | 0,9934 | −0,66% |
| 108 | DeepSeek C (alur tetap) | BBNI | 26 Okt | SELL (−3,46%) | 27 Okt @ 3.460 | 28 Okt @ 3.350 | 0,9643 | −3,57% |
| 109 | DeepSeek C (alur tetap) | BBNI | 5 Nov | HOLD (+1,81%) | 6 Nov @ 3.290 | 9 Nov @ 3.380 | 1,0233 | +2,33% |
| 110 | DeepSeek C (alur tetap) | BBNI | 10 Nov | BUY (+2,06%) | 11 Nov @ 3.400 | 12 Nov @ 3.470 | 1,0165 | +1,65% |
| 111 | DeepSeek C (alur tetap) | BBNI | 16 Nov | HOLD (−0,83%) | 17 Nov @ 3.600 | 18 Nov @ 3.570 | 0,9877 | −1,23% |
| 112 | DeepSeek C (alur tetap) | BBNI | 19 Nov | HOLD (−1,12%) | 20 Nov @ 3.570 | 23 Nov @ 3.540 | 0,9876 | −1,24% |
| 113 | RSI | BBCA | 26 Okt | BUY (+6,78%) | 27 Okt @ 4.940 | 28 Okt @ 5.275 | 1,0635 | +6,35% |
| 114 | RSI | BBCA | 3 Nov | BUY (+5,89%) | 4 Nov @ 4.840 | 5 Nov @ 5.125 | 1,0547 | +5,47% |
| 115 | Momentum 5 hari | BBCA | 26 Okt | BUY (+6,78%) | 27 Okt @ 4.940 | 28 Okt @ 5.275 | 1,0635 | +6,35% |
| 116 | Momentum 5 hari | BBCA | 5 Nov | BUY (+3,90%) | 6 Nov @ 5.025 | 9 Nov @ 5.325 | 1,0555 | +5,55% |
| 117 | Momentum 5 hari | BBCA | 9 Nov | HOLD (0,00%) | 10 Nov @ 5.325 | 11 Nov @ 5.325 | 0,9960 | −0,40% |
| 118 | Momentum 5 hari | BBCA | 11 Nov | BUY (+3,29%) | 12 Nov @ 5.325 | 13 Nov @ 5.500 | 1,0287 | +2,87% |
| 119 | Momentum 5 hari | BBCA | 13 Nov | HOLD (0,00%) | 16 Nov @ 5.500 | 17 Nov @ 5.500 | 0,9960 | −0,40% |
| 120 | Momentum 5 hari | BBCA | 17 Nov | BUY (+2,73%) | 18 Nov @ 5.600 | 19 Nov @ 5.650 | 1,0049 | +0,49% |
| 121 | Momentum 5 hari | BBCA | 19 Nov | HOLD (+0,44%) | 20 Nov @ 5.600 | 23 Nov @ 5.675 | 1,0093 | +0,93% |
| 122 | Momentum 5 hari | BBCA | 24 Nov | HOLD (+1,72%) | 25 Nov @ 5.825 | 26 Nov @ 5.900 | 1,0088 | +0,88% |
| 123 | Momentum 5 hari | BBRI | 26 Okt | HOLD (+0,34%) | 27 Okt @ 2.860 | 28 Okt @ 2.920 | 1,0169 | +1,69% |
| 124 | Momentum 5 hari | BBRI | 28 Okt | SELL (−4,11%) | 29 Okt @ 2.940 | 30 Okt @ 2.800 | 0,9486 | −5,14% |
| 125 | Momentum 5 hari | BBRI | 10 Nov | BUY (+7,45%) | 11 Nov @ 2.850 | 12 Nov @ 3.030 | 1,0589 | +5,89% |
| 126 | Momentum 5 hari | BBRI | 12 Nov | BUY (+2,31%) | 13 Nov @ 3.030 | 16 Nov @ 3.100 | 1,0190 | +1,90% |
| 127 | Momentum 5 hari | BBRI | 16 Nov | HOLD (−1,94%) | 17 Nov @ 3.100 | 18 Nov @ 3.040 | 0,9767 | −2,33% |
| 128 | Momentum 5 hari | BBRI | 18 Nov | HOLD (+1,32%) | 19 Nov @ 3.040 | 20 Nov @ 3.080 | 1,0091 | +0,91% |
| 129 | Momentum 5 hari | BMRI | 26 Okt | HOLD (−1,79%) | 27 Okt @ 3.880 | 28 Okt @ 3.840 | 0,9857 | −1,43% |
| 130 | Momentum 5 hari | BMRI | 28 Okt | SELL (−3,12%) | 29 Okt @ 3.830 | 30 Okt @ 3.720 | 0,9674 | −3,26% |
| 131 | Momentum 5 hari | BMRI | 10 Nov | BUY (+3,73%) | 11 Nov @ 3.760 | 12 Nov @ 3.890 | 1,0304 | +3,04% |
| 132 | Momentum 5 hari | BMRI | 12 Nov | HOLD (+0,26%) | 13 Nov @ 3.890 | 16 Nov @ 3.900 | 0,9986 | −0,14% |
| 133 | Momentum 5 hari | BMRI | 16 Nov | HOLD (+0,51%) | 17 Nov @ 3.900 | 18 Nov @ 3.920 | 1,0011 | +0,11% |
| 134 | Momentum 5 hari | BMRI | 18 Nov | HOLD (−0,77%) | 19 Nov @ 3.920 | 20 Nov @ 3.890 | 0,9884 | −1,16% |
| 135 | Momentum 5 hari | BMRI | 25 Nov | HOLD (+0,50%) | 26 Nov @ 4.010 | 27 Nov @ 4.020 | 0,9985 | −0,15% |
| 136 | Momentum 5 hari | BBNI | 26 Okt | SELL (−3,46%) | 27 Okt @ 3.460 | 28 Okt @ 3.350 | 0,9643 | −3,57% |
| 137 | Momentum 5 hari | BBNI | 28 Okt | HOLD (−0,90%) | 29 Okt @ 3.390 | 30 Okt @ 3.320 | 0,9754 | −2,46% |
| 138 | Momentum 5 hari | BBNI | 5 Nov | HOLD (+1,81%) | 6 Nov @ 3.290 | 9 Nov @ 3.380 | 1,0233 | +2,33% |
| 139 | Momentum 5 hari | BBNI | 9 Nov | HOLD (−0,30%) | 10 Nov @ 3.400 | 11 Nov @ 3.370 | 0,9872 | −1,28% |
| 140 | Momentum 5 hari | BBNI | 11 Nov | BUY (+4,75%) | 12 Nov @ 3.390 | 13 Nov @ 3.530 | 1,0371 | +3,71% |
| 141 | Momentum 5 hari | BBNI | 13 Nov | BUY (+3,12%) | 16 Nov @ 3.530 | 17 Nov @ 3.640 | 1,0270 | +2,70% |
| 142 | Momentum 5 hari | BBNI | 17 Nov | HOLD (−1,65%) | 18 Nov @ 3.640 | 19 Nov @ 3.580 | 0,9796 | −2,04% |
| 143 | Momentum 5 hari | BBNI | 19 Nov | HOLD (−1,12%) | 20 Nov @ 3.570 | 23 Nov @ 3.540 | 0,9876 | −1,24% |
| 144 | Selalu BUY | BBCA | 26 Okt | BUY (+6,78%) | 27 Okt @ 4.940 | 28 Okt @ 5.275 | 1,0635 | +6,35% |
| 145 | Selalu BUY | BBCA | 28 Okt | SELL (−5,59%) | 29 Okt @ 5.275 | 30 Okt @ 4.980 | 0,9403 | −5,97% |
| 146 | Selalu BUY | BBCA | 30 Okt | SELL (−2,81%) | 2 Nov @ 5.025 | 3 Nov @ 4.840 | 0,9593 | −4,07% |
| 147 | Selalu BUY | BBCA | 3 Nov | BUY (+5,89%) | 4 Nov @ 4.840 | 5 Nov @ 5.125 | 1,0547 | +5,47% |
| 148 | Selalu BUY | BBCA | 5 Nov | BUY (+3,90%) | 6 Nov @ 5.025 | 9 Nov @ 5.325 | 1,0555 | +5,55% |
| 149 | Selalu BUY | BBCA | 9 Nov | HOLD (0,00%) | 10 Nov @ 5.325 | 11 Nov @ 5.325 | 0,9960 | −0,40% |
| 150 | Selalu BUY | BBCA | 11 Nov | BUY (+3,29%) | 12 Nov @ 5.325 | 13 Nov @ 5.500 | 1,0287 | +2,87% |
| 151 | Selalu BUY | BBCA | 13 Nov | HOLD (0,00%) | 16 Nov @ 5.500 | 17 Nov @ 5.500 | 0,9960 | −0,40% |
| 152 | Selalu BUY | BBCA | 17 Nov | BUY (+2,73%) | 18 Nov @ 5.600 | 19 Nov @ 5.650 | 1,0049 | +0,49% |
| 153 | Selalu BUY | BBCA | 19 Nov | HOLD (+0,44%) | 20 Nov @ 5.600 | 23 Nov @ 5.675 | 1,0093 | +0,93% |
| 154 | Selalu BUY | BBCA | 23 Nov | BUY (+2,64%) | 24 Nov @ 5.775 | 25 Nov @ 5.825 | 1,0046 | +0,46% |
| 155 | Selalu BUY | BBCA | 25 Nov | BUY (+3,00%) | 26 Nov @ 5.825 | 27 Nov @ 6.000 | 1,0259 | +2,59% |
| 156 | Selalu BUY | BBRI | 26 Okt | HOLD (+0,34%) | 27 Okt @ 2.860 | 28 Okt @ 2.920 | 1,0169 | +1,69% |
| 157 | Selalu BUY | BBRI | 28 Okt | SELL (−4,11%) | 29 Okt @ 2.940 | 30 Okt @ 2.800 | 0,9486 | −5,14% |
| 158 | Selalu BUY | BBRI | 30 Okt | SELL (−5,00%) | 2 Nov @ 2.800 | 3 Nov @ 2.660 | 0,9462 | −5,38% |
| 159 | Selalu BUY | BBRI | 3 Nov | HOLD (+1,88%) | 4 Nov @ 2.660 | 5 Nov @ 2.710 | 1,0147 | +1,47% |
| 160 | Selalu BUY | BBRI | 5 Nov | BUY (+4,06%) | 6 Nov @ 2.710 | 9 Nov @ 2.820 | 1,0364 | +3,64% |
| 161 | Selalu BUY | BBRI | 9 Nov | HOLD (+1,42%) | 10 Nov @ 2.830 | 11 Nov @ 2.860 | 1,0066 | +0,66% |
| 162 | Selalu BUY | BBRI | 11 Nov | BUY (+6,99%) | 12 Nov @ 2.860 | 13 Nov @ 3.060 | 1,0657 | +6,57% |
| 163 | Selalu BUY | BBRI | 13 Nov | HOLD (+1,31%) | 16 Nov @ 3.060 | 17 Nov @ 3.100 | 1,0090 | +0,90% |
| 164 | Selalu BUY | BBRI | 17 Nov | HOLD (−0,32%) | 18 Nov @ 3.110 | 19 Nov @ 3.090 | 0,9896 | −1,04% |
| 165 | Selalu BUY | BBRI | 19 Nov | HOLD (−0,65%) | 20 Nov @ 3.060 | 23 Nov @ 3.070 | 0,9993 | −0,07% |
| 166 | Selalu BUY | BBRI | 23 Nov | HOLD (0,00%) | 24 Nov @ 3.110 | 25 Nov @ 3.070 | 0,9832 | −1,68% |
| 167 | Selalu BUY | BBRI | 25 Nov | HOLD (+0,98%) | 26 Nov @ 3.060 | 27 Nov @ 3.100 | 1,0090 | +0,90% |
| 168 | Selalu BUY | BMRI | 26 Okt | HOLD (−1,79%) | 27 Okt @ 3.880 | 28 Okt @ 3.840 | 0,9857 | −1,43% |
| 169 | Selalu BUY | BMRI | 28 Okt | SELL (−3,12%) | 29 Okt @ 3.830 | 30 Okt @ 3.720 | 0,9674 | −3,26% |
| 170 | Selalu BUY | BMRI | 30 Okt | SELL (−3,49%) | 2 Nov @ 3.720 | 3 Nov @ 3.590 | 0,9612 | −3,88% |
| 171 | Selalu BUY | BMRI | 3 Nov | HOLD (+0,56%) | 4 Nov @ 3.570 | 5 Nov @ 3.610 | 1,0072 | +0,72% |
| 172 | Selalu BUY | BMRI | 5 Nov | BUY (+2,77%) | 6 Nov @ 3.580 | 9 Nov @ 3.710 | 1,0322 | +3,22% |
| 173 | Selalu BUY | BMRI | 9 Nov | HOLD (+1,62%) | 10 Nov @ 3.720 | 11 Nov @ 3.770 | 1,0094 | +0,94% |
| 174 | Selalu BUY | BMRI | 11 Nov | BUY (+3,18%) | 12 Nov @ 3.770 | 13 Nov @ 3.890 | 1,0277 | +2,77% |
| 175 | Selalu BUY | BMRI | 13 Nov | HOLD (+1,29%) | 16 Nov @ 3.900 | 17 Nov @ 3.940 | 1,0062 | +0,62% |
| 176 | Selalu BUY | BMRI | 17 Nov | HOLD (−0,76%) | 18 Nov @ 3.960 | 19 Nov @ 3.910 | 0,9834 | −1,66% |
| 177 | Selalu BUY | BMRI | 19 Nov | HOLD (−0,77%) | 20 Nov @ 3.890 | 23 Nov @ 3.880 | 0,9934 | −0,66% |
| 178 | Selalu BUY | BMRI | 23 Nov | BUY (+3,09%) | 24 Nov @ 3.940 | 25 Nov @ 4.000 | 1,0112 | +1,12% |
| 179 | Selalu BUY | BMRI | 25 Nov | HOLD (+0,50%) | 26 Nov @ 4.010 | 27 Nov @ 4.020 | 0,9985 | −0,15% |
| 180 | Selalu BUY | BBNI | 26 Okt | SELL (−3,46%) | 27 Okt @ 3.460 | 28 Okt @ 3.350 | 0,9643 | −3,57% |
| 181 | Selalu BUY | BBNI | 28 Okt | HOLD (−0,90%) | 29 Okt @ 3.390 | 30 Okt @ 3.320 | 0,9754 | −2,46% |
| 182 | Selalu BUY | BBNI | 30 Okt | SELL (−3,61%) | 2 Nov @ 3.340 | 3 Nov @ 3.200 | 0,9543 | −4,57% |
| 183 | Selalu BUY | BBNI | 3 Nov | BUY (+3,75%) | 4 Nov @ 3.190 | 5 Nov @ 3.320 | 1,0366 | +3,66% |
| 184 | Selalu BUY | BBNI | 5 Nov | HOLD (+1,81%) | 6 Nov @ 3.290 | 9 Nov @ 3.380 | 1,0233 | +2,33% |
| 185 | Selalu BUY | BBNI | 9 Nov | HOLD (−0,30%) | 10 Nov @ 3.400 | 11 Nov @ 3.370 | 0,9872 | −1,28% |
| 186 | Selalu BUY | BBNI | 11 Nov | BUY (+4,75%) | 12 Nov @ 3.390 | 13 Nov @ 3.530 | 1,0371 | +3,71% |
| 187 | Selalu BUY | BBNI | 13 Nov | BUY (+3,12%) | 16 Nov @ 3.530 | 17 Nov @ 3.640 | 1,0270 | +2,70% |
| 188 | Selalu BUY | BBNI | 17 Nov | HOLD (−1,65%) | 18 Nov @ 3.640 | 19 Nov @ 3.580 | 0,9796 | −2,04% |
| 189 | Selalu BUY | BBNI | 19 Nov | HOLD (−1,12%) | 20 Nov @ 3.570 | 23 Nov @ 3.540 | 0,9876 | −1,24% |
| 190 | Selalu BUY | BBNI | 23 Nov | HOLD (+1,13%) | 24 Nov @ 3.580 | 25 Nov @ 3.580 | 0,9960 | −0,40% |
| 191 | Selalu BUY | BBNI | 25 Nov | HOLD (+0,84%) | 26 Nov @ 3.580 | 27 Nov @ 3.610 | 1,0044 | +0,44% |

## Simulasi 1, horizon T+3

Beli di harga buka T+1, jual di harga tutup T+3.

| No | Strategi | Bank | Sinyal | Label T+3 (return T ke T+3) | Beli (harga buka) | Jual (harga tutup) | Faktor | Return |
|---:|---|---|---|---|---|---|---:|---:|
| 1 | Claude A (agen + berita) | BBCA | 4 Nov | BUY (+8,01%) | 5 Nov @ 5.050 | 9 Nov @ 5.325 | 1,0502 | +5,02% |
| 2 | Claude A (agen + berita) | BBCA | 9 Nov | BUY (+2,82%) | 10 Nov @ 5.325 | 12 Nov @ 5.475 | 1,0241 | +2,41% |
| 3 | Claude A (agen + berita) | BBCA | 12 Nov | HOLD (+0,46%) | 13 Nov @ 5.475 | 17 Nov @ 5.500 | 1,0006 | +0,06% |
| 4 | Claude A (agen + berita) | BBCA | 17 Nov | HOLD (+0,91%) | 18 Nov @ 5.600 | 20 Nov @ 5.550 | 0,9871 | −1,29% |
| 5 | Claude A (agen + berita) | BBCA | 20 Nov | BUY (+4,96%) | 23 Nov @ 5.475 | 25 Nov @ 5.825 | 1,0597 | +5,97% |
| 6 | Claude A (agen + berita) | BBRI | 4 Nov | BUY (+4,83%) | 5 Nov @ 2.760 | 9 Nov @ 2.820 | 1,0177 | +1,77% |
| 7 | Claude A (agen + berita) | BBRI | 12 Nov | BUY (+2,31%) | 13 Nov @ 3.030 | 17 Nov @ 3.100 | 1,0190 | +1,90% |
| 8 | Claude A (agen + berita) | BBRI | 17 Nov | HOLD (−0,65%) | 18 Nov @ 3.110 | 20 Nov @ 3.080 | 0,9864 | −1,36% |
| 9 | Claude A (agen + berita) | BBRI | 20 Nov | HOLD (−0,32%) | 23 Nov @ 3.060 | 25 Nov @ 3.070 | 0,9993 | −0,07% |
| 10 | Claude A (agen + berita) | BMRI | 26 Okt | SELL (−4,86%) | 27 Okt @ 3.880 | 29 Okt @ 3.720 | 0,9549 | −4,51% |
| 11 | Claude A (agen + berita) | BMRI | 10 Nov | BUY (+3,73%) | 11 Nov @ 3.760 | 13 Nov @ 3.890 | 1,0304 | +3,04% |
| 12 | Claude A (agen + berita) | BMRI | 13 Nov | HOLD (+0,77%) | 16 Nov @ 3.900 | 18 Nov @ 3.920 | 1,0011 | +0,11% |
| 13 | Claude A (agen + berita) | BMRI | 19 Nov | BUY (+2,05%) | 20 Nov @ 3.890 | 24 Nov @ 3.990 | 1,0216 | +2,16% |
| 14 | Claude A (agen + berita) | BBNI | 26 Okt | SELL (−6,63%) | 27 Okt @ 3.460 | 29 Okt @ 3.240 | 0,9327 | −6,73% |
| 15 | Claude A (agen + berita) | BBNI | 9 Nov | BUY (+2,66%) | 10 Nov @ 3.400 | 12 Nov @ 3.470 | 1,0165 | +1,65% |
| 16 | Claude A (agen + berita) | BBNI | 12 Nov | BUY (+4,90%) | 13 Nov @ 3.480 | 17 Nov @ 3.640 | 1,0418 | +4,18% |
| 17 | Claude A (agen + berita) | BBNI | 17 Nov | SELL (−2,20%) | 18 Nov @ 3.640 | 20 Nov @ 3.560 | 0,9741 | −2,59% |
| 18 | Claude A (agen + berita) | BBNI | 20 Nov | HOLD (+0,56%) | 23 Nov @ 3.550 | 25 Nov @ 3.580 | 1,0044 | +0,44% |
| 19 | DeepSeek A (agen + berita) | BBCA | 26 Okt | HOLD (0,00%) | 27 Okt @ 4.940 | 29 Okt @ 4.940 | 0,9960 | −0,40% |
| 20 | DeepSeek A (agen + berita) | BBCA | 3 Nov | BUY (+7,44%) | 4 Nov @ 4.840 | 6 Nov @ 5.200 | 1,0701 | +7,01% |
| 21 | DeepSeek A (agen + berita) | BBCA | 9 Nov | BUY (+2,82%) | 10 Nov @ 5.325 | 12 Nov @ 5.475 | 1,0241 | +2,41% |
| 22 | DeepSeek A (agen + berita) | BBCA | 12 Nov | HOLD (+0,46%) | 13 Nov @ 5.475 | 17 Nov @ 5.500 | 1,0006 | +0,06% |
| 23 | DeepSeek A (agen + berita) | BBCA | 17 Nov | HOLD (+0,91%) | 18 Nov @ 5.600 | 20 Nov @ 5.550 | 0,9871 | −1,29% |
| 24 | DeepSeek A (agen + berita) | BBCA | 20 Nov | BUY (+4,96%) | 23 Nov @ 5.475 | 25 Nov @ 5.825 | 1,0597 | +5,97% |
| 25 | DeepSeek A (agen + berita) | BBRI | 12 Nov | BUY (+2,31%) | 13 Nov @ 3.030 | 17 Nov @ 3.100 | 1,0190 | +1,90% |
| 26 | DeepSeek A (agen + berita) | BBRI | 17 Nov | HOLD (−0,65%) | 18 Nov @ 3.110 | 20 Nov @ 3.080 | 0,9864 | −1,36% |
| 27 | DeepSeek A (agen + berita) | BBRI | 20 Nov | HOLD (−0,32%) | 23 Nov @ 3.060 | 25 Nov @ 3.070 | 0,9993 | −0,07% |
| 28 | DeepSeek A (agen + berita) | BMRI | 5 Nov | BUY (+3,88%) | 6 Nov @ 3.580 | 10 Nov @ 3.750 | 1,0433 | +4,33% |
| 29 | DeepSeek A (agen + berita) | BMRI | 12 Nov | HOLD (+1,29%) | 13 Nov @ 3.890 | 17 Nov @ 3.940 | 1,0088 | +0,88% |
| 30 | DeepSeek A (agen + berita) | BMRI | 17 Nov | HOLD (−1,27%) | 18 Nov @ 3.960 | 20 Nov @ 3.890 | 0,9784 | −2,16% |
| 31 | DeepSeek A (agen + berita) | BMRI | 20 Nov | BUY (+2,83%) | 23 Nov @ 3.850 | 25 Nov @ 4.000 | 1,0348 | +3,48% |
| 32 | DeepSeek A (agen + berita) | BBNI | 5 Nov | BUY (+2,41%) | 6 Nov @ 3.290 | 10 Nov @ 3.400 | 1,0293 | +2,93% |
| 33 | DeepSeek A (agen + berita) | BBNI | 10 Nov | BUY (+3,82%) | 11 Nov @ 3.400 | 13 Nov @ 3.530 | 1,0341 | +3,41% |
| 34 | DeepSeek A (agen + berita) | BBNI | 16 Nov | HOLD (−0,56%) | 17 Nov @ 3.600 | 19 Nov @ 3.580 | 0,9905 | −0,95% |
| 35 | DeepSeek A (agen + berita) | BBNI | 19 Nov | HOLD (−0,28%) | 20 Nov @ 3.570 | 24 Nov @ 3.570 | 0,9960 | −0,40% |
| 36 | Claude B (agen tanpa berita) | BBCA | 11 Nov | BUY (+5,16%) | 12 Nov @ 5.325 | 16 Nov @ 5.600 | 1,0474 | +4,74% |
| 37 | Claude B (agen tanpa berita) | BBCA | 17 Nov | HOLD (+0,91%) | 18 Nov @ 5.600 | 20 Nov @ 5.550 | 0,9871 | −1,29% |
| 38 | Claude B (agen tanpa berita) | BBRI | 12 Nov | BUY (+2,31%) | 13 Nov @ 3.030 | 17 Nov @ 3.100 | 1,0190 | +1,90% |
| 39 | Claude B (agen tanpa berita) | BBRI | 17 Nov | HOLD (−0,65%) | 18 Nov @ 3.110 | 20 Nov @ 3.080 | 0,9864 | −1,36% |
| 40 | Claude B (agen tanpa berita) | BBRI | 20 Nov | HOLD (−0,32%) | 23 Nov @ 3.060 | 25 Nov @ 3.070 | 0,9993 | −0,07% |
| 41 | Claude B (agen tanpa berita) | BMRI | 16 Nov | HOLD (+0,26%) | 17 Nov @ 3.900 | 19 Nov @ 3.910 | 0,9986 | −0,14% |
| 42 | Claude B (agen tanpa berita) | BMRI | 19 Nov | BUY (+2,05%) | 20 Nov @ 3.890 | 24 Nov @ 3.990 | 1,0216 | +2,16% |
| 43 | Claude B (agen tanpa berita) | BBNI | 9 Nov | BUY (+2,66%) | 10 Nov @ 3.400 | 12 Nov @ 3.470 | 1,0165 | +1,65% |
| 44 | Claude B (agen tanpa berita) | BBNI | 12 Nov | BUY (+4,90%) | 13 Nov @ 3.480 | 17 Nov @ 3.640 | 1,0418 | +4,18% |
| 45 | Claude B (agen tanpa berita) | BBNI | 17 Nov | SELL (−2,20%) | 18 Nov @ 3.640 | 20 Nov @ 3.560 | 0,9741 | −2,59% |
| 46 | Claude B (agen tanpa berita) | BBNI | 20 Nov | HOLD (+0,56%) | 23 Nov @ 3.550 | 25 Nov @ 3.580 | 1,0044 | +0,44% |
| 47 | DeepSeek B (agen tanpa berita) | BBCA | 26 Okt | HOLD (0,00%) | 27 Okt @ 4.940 | 29 Okt @ 4.940 | 0,9960 | −0,40% |
| 48 | DeepSeek B (agen tanpa berita) | BBCA | 3 Nov | BUY (+7,44%) | 4 Nov @ 4.840 | 6 Nov @ 5.200 | 1,0701 | +7,01% |
| 49 | DeepSeek B (agen tanpa berita) | BBCA | 13 Nov | BUY (+4,55%) | 16 Nov @ 5.500 | 18 Nov @ 5.750 | 1,0413 | +4,13% |
| 50 | DeepSeek B (agen tanpa berita) | BBRI | 12 Nov | BUY (+2,31%) | 13 Nov @ 3.030 | 17 Nov @ 3.100 | 1,0190 | +1,90% |
| 51 | DeepSeek B (agen tanpa berita) | BBRI | 17 Nov | HOLD (−0,65%) | 18 Nov @ 3.110 | 20 Nov @ 3.080 | 0,9864 | −1,36% |
| 52 | DeepSeek B (agen tanpa berita) | BBRI | 20 Nov | HOLD (−0,32%) | 23 Nov @ 3.060 | 25 Nov @ 3.070 | 0,9993 | −0,07% |
| 53 | DeepSeek B (agen tanpa berita) | BMRI | 12 Nov | HOLD (+1,29%) | 13 Nov @ 3.890 | 17 Nov @ 3.940 | 1,0088 | +0,88% |
| 54 | DeepSeek B (agen tanpa berita) | BMRI | 17 Nov | HOLD (−1,27%) | 18 Nov @ 3.960 | 20 Nov @ 3.890 | 0,9784 | −2,16% |
| 55 | DeepSeek B (agen tanpa berita) | BMRI | 20 Nov | BUY (+2,83%) | 23 Nov @ 3.850 | 25 Nov @ 4.000 | 1,0348 | +3,48% |
| 56 | DeepSeek B (agen tanpa berita) | BBNI | 5 Nov | BUY (+2,41%) | 6 Nov @ 3.290 | 10 Nov @ 3.400 | 1,0293 | +2,93% |
| 57 | DeepSeek B (agen tanpa berita) | BBNI | 16 Nov | HOLD (−0,56%) | 17 Nov @ 3.600 | 19 Nov @ 3.580 | 0,9905 | −0,95% |
| 58 | DeepSeek B (agen tanpa berita) | BBNI | 19 Nov | HOLD (−0,28%) | 20 Nov @ 3.570 | 24 Nov @ 3.570 | 0,9960 | −0,40% |
| 59 | Claude C (alur tetap) | BBCA | 9 Nov | BUY (+2,82%) | 10 Nov @ 5.325 | 12 Nov @ 5.475 | 1,0241 | +2,41% |
| 60 | Claude C (alur tetap) | BBCA | 12 Nov | HOLD (+0,46%) | 13 Nov @ 5.475 | 17 Nov @ 5.500 | 1,0006 | +0,06% |
| 61 | Claude C (alur tetap) | BBCA | 17 Nov | HOLD (+0,91%) | 18 Nov @ 5.600 | 20 Nov @ 5.550 | 0,9871 | −1,29% |
| 62 | Claude C (alur tetap) | BBCA | 20 Nov | BUY (+4,96%) | 23 Nov @ 5.475 | 25 Nov @ 5.825 | 1,0597 | +5,97% |
| 63 | Claude C (alur tetap) | BBRI | 26 Okt | SELL (−3,44%) | 27 Okt @ 2.860 | 29 Okt @ 2.810 | 0,9786 | −2,14% |
| 64 | Claude C (alur tetap) | BBRI | 12 Nov | BUY (+2,31%) | 13 Nov @ 3.030 | 17 Nov @ 3.100 | 1,0190 | +1,90% |
| 65 | Claude C (alur tetap) | BBRI | 17 Nov | HOLD (−0,65%) | 18 Nov @ 3.110 | 20 Nov @ 3.080 | 0,9864 | −1,36% |
| 66 | Claude C (alur tetap) | BBRI | 20 Nov | HOLD (−0,32%) | 23 Nov @ 3.060 | 25 Nov @ 3.070 | 0,9993 | −0,07% |
| 67 | Claude C (alur tetap) | BMRI | 12 Nov | HOLD (+1,29%) | 13 Nov @ 3.890 | 17 Nov @ 3.940 | 1,0088 | +0,88% |
| 68 | Claude C (alur tetap) | BMRI | 17 Nov | HOLD (−1,27%) | 18 Nov @ 3.960 | 20 Nov @ 3.890 | 0,9784 | −2,16% |
| 69 | Claude C (alur tetap) | BMRI | 20 Nov | BUY (+2,83%) | 23 Nov @ 3.850 | 25 Nov @ 4.000 | 1,0348 | +3,48% |
| 70 | Claude C (alur tetap) | BBNI | 9 Nov | BUY (+2,66%) | 10 Nov @ 3.400 | 12 Nov @ 3.470 | 1,0165 | +1,65% |
| 71 | Claude C (alur tetap) | BBNI | 12 Nov | BUY (+4,90%) | 13 Nov @ 3.480 | 17 Nov @ 3.640 | 1,0418 | +4,18% |
| 72 | Claude C (alur tetap) | BBNI | 17 Nov | SELL (−2,20%) | 18 Nov @ 3.640 | 20 Nov @ 3.560 | 0,9741 | −2,59% |
| 73 | Claude C (alur tetap) | BBNI | 20 Nov | HOLD (+0,56%) | 23 Nov @ 3.550 | 25 Nov @ 3.580 | 1,0044 | +0,44% |
| 74 | DeepSeek C (alur tetap) | BBCA | 26 Okt | HOLD (0,00%) | 27 Okt @ 4.940 | 29 Okt @ 4.940 | 0,9960 | −0,40% |
| 75 | DeepSeek C (alur tetap) | BBCA | 3 Nov | BUY (+7,44%) | 4 Nov @ 4.840 | 6 Nov @ 5.200 | 1,0701 | +7,01% |
| 76 | DeepSeek C (alur tetap) | BBCA | 9 Nov | BUY (+2,82%) | 10 Nov @ 5.325 | 12 Nov @ 5.475 | 1,0241 | +2,41% |
| 77 | DeepSeek C (alur tetap) | BBCA | 12 Nov | HOLD (+0,46%) | 13 Nov @ 5.475 | 17 Nov @ 5.500 | 1,0006 | +0,06% |
| 78 | DeepSeek C (alur tetap) | BBCA | 19 Nov | BUY (+2,65%) | 20 Nov @ 5.600 | 24 Nov @ 5.800 | 1,0316 | +3,16% |
| 79 | DeepSeek C (alur tetap) | BBCA | 24 Nov | BUY (+3,45%) | 25 Nov @ 5.825 | 27 Nov @ 6.000 | 1,0259 | +2,59% |
| 80 | DeepSeek C (alur tetap) | BBRI | 26 Okt | SELL (−3,44%) | 27 Okt @ 2.860 | 29 Okt @ 2.810 | 0,9786 | −2,14% |
| 81 | DeepSeek C (alur tetap) | BBRI | 29 Okt | SELL (−5,34%) | 30 Okt @ 2.800 | 3 Nov @ 2.660 | 0,9462 | −5,38% |
| 82 | DeepSeek C (alur tetap) | BBRI | 10 Nov | BUY (+8,51%) | 11 Nov @ 2.850 | 13 Nov @ 3.060 | 1,0694 | +6,94% |
| 83 | DeepSeek C (alur tetap) | BBRI | 13 Nov | HOLD (−0,65%) | 16 Nov @ 3.060 | 18 Nov @ 3.040 | 0,9895 | −1,05% |
| 84 | DeepSeek C (alur tetap) | BBRI | 18 Nov | HOLD (+0,99%) | 19 Nov @ 3.040 | 23 Nov @ 3.070 | 1,0058 | +0,58% |
| 85 | DeepSeek C (alur tetap) | BMRI | 9 Nov | BUY (+4,85%) | 10 Nov @ 3.720 | 12 Nov @ 3.890 | 1,0415 | +4,15% |
| 86 | DeepSeek C (alur tetap) | BMRI | 12 Nov | HOLD (+1,29%) | 13 Nov @ 3.890 | 17 Nov @ 3.940 | 1,0088 | +0,88% |
| 87 | DeepSeek C (alur tetap) | BMRI | 17 Nov | HOLD (−1,27%) | 18 Nov @ 3.960 | 20 Nov @ 3.890 | 0,9784 | −2,16% |
| 88 | DeepSeek C (alur tetap) | BMRI | 20 Nov | BUY (+2,83%) | 23 Nov @ 3.850 | 25 Nov @ 4.000 | 1,0348 | +3,48% |
| 89 | DeepSeek C (alur tetap) | BBNI | 26 Okt | SELL (−6,63%) | 27 Okt @ 3.460 | 29 Okt @ 3.240 | 0,9327 | −6,73% |
| 90 | DeepSeek C (alur tetap) | BBNI | 5 Nov | BUY (+2,41%) | 6 Nov @ 3.290 | 10 Nov @ 3.400 | 1,0293 | +2,93% |
| 91 | DeepSeek C (alur tetap) | BBNI | 10 Nov | BUY (+3,82%) | 11 Nov @ 3.400 | 13 Nov @ 3.530 | 1,0341 | +3,41% |
| 92 | DeepSeek C (alur tetap) | BBNI | 16 Nov | HOLD (−0,56%) | 17 Nov @ 3.600 | 19 Nov @ 3.580 | 0,9905 | −0,95% |
| 93 | DeepSeek C (alur tetap) | BBNI | 19 Nov | HOLD (−0,28%) | 20 Nov @ 3.570 | 24 Nov @ 3.570 | 0,9960 | −0,40% |
| 94 | RSI | BBCA | 26 Okt | HOLD (0,00%) | 27 Okt @ 4.940 | 29 Okt @ 4.940 | 0,9960 | −0,40% |
| 95 | RSI | BBCA | 3 Nov | BUY (+7,44%) | 4 Nov @ 4.840 | 6 Nov @ 5.200 | 1,0701 | +7,01% |
| 96 | Momentum 5 hari | BBCA | 26 Okt | HOLD (0,00%) | 27 Okt @ 4.940 | 29 Okt @ 4.940 | 0,9960 | −0,40% |
| 97 | Momentum 5 hari | BBCA | 5 Nov | BUY (+3,41%) | 6 Nov @ 5.025 | 10 Nov @ 5.300 | 1,0505 | +5,05% |
| 98 | Momentum 5 hari | BBCA | 10 Nov | BUY (+3,77%) | 11 Nov @ 5.350 | 13 Nov @ 5.500 | 1,0239 | +2,39% |
| 99 | Momentum 5 hari | BBCA | 13 Nov | BUY (+4,55%) | 16 Nov @ 5.500 | 18 Nov @ 5.750 | 1,0413 | +4,13% |
| 100 | Momentum 5 hari | BBCA | 18 Nov | HOLD (−1,30%) | 19 Nov @ 5.675 | 23 Nov @ 5.675 | 0,9960 | −0,40% |
| 101 | Momentum 5 hari | BBCA | 24 Nov | BUY (+3,45%) | 25 Nov @ 5.825 | 27 Nov @ 6.000 | 1,0259 | +2,59% |
| 102 | Momentum 5 hari | BBRI | 26 Okt | SELL (−3,44%) | 27 Okt @ 2.860 | 29 Okt @ 2.810 | 0,9786 | −2,14% |
| 103 | Momentum 5 hari | BBRI | 10 Nov | BUY (+8,51%) | 11 Nov @ 2.850 | 13 Nov @ 3.060 | 1,0694 | +6,94% |
| 104 | Momentum 5 hari | BBRI | 13 Nov | HOLD (−0,65%) | 16 Nov @ 3.060 | 18 Nov @ 3.040 | 0,9895 | −1,05% |
| 105 | Momentum 5 hari | BBRI | 18 Nov | HOLD (+0,99%) | 19 Nov @ 3.040 | 23 Nov @ 3.070 | 1,0058 | +0,58% |
| 106 | Momentum 5 hari | BMRI | 26 Okt | SELL (−4,86%) | 27 Okt @ 3.880 | 29 Okt @ 3.720 | 0,9549 | −4,51% |
| 107 | Momentum 5 hari | BMRI | 10 Nov | BUY (+3,73%) | 11 Nov @ 3.760 | 13 Nov @ 3.890 | 1,0304 | +3,04% |
| 108 | Momentum 5 hari | BMRI | 13 Nov | HOLD (+0,77%) | 16 Nov @ 3.900 | 18 Nov @ 3.920 | 1,0011 | +0,11% |
| 109 | Momentum 5 hari | BMRI | 18 Nov | HOLD (−1,02%) | 19 Nov @ 3.920 | 23 Nov @ 3.880 | 0,9858 | −1,42% |
| 110 | Momentum 5 hari | BBNI | 26 Okt | SELL (−6,63%) | 27 Okt @ 3.460 | 29 Okt @ 3.240 | 0,9327 | −6,73% |
| 111 | Momentum 5 hari | BBNI | 5 Nov | BUY (+2,41%) | 6 Nov @ 3.290 | 10 Nov @ 3.400 | 1,0293 | +2,93% |
| 112 | Momentum 5 hari | BBNI | 10 Nov | BUY (+3,82%) | 11 Nov @ 3.400 | 13 Nov @ 3.530 | 1,0341 | +3,41% |
| 113 | Momentum 5 hari | BBNI | 13 Nov | HOLD (+1,13%) | 16 Nov @ 3.530 | 18 Nov @ 3.570 | 1,0073 | +0,73% |
| 114 | Momentum 5 hari | BBNI | 18 Nov | HOLD (−0,84%) | 19 Nov @ 3.570 | 23 Nov @ 3.540 | 0,9876 | −1,24% |
| 115 | Selalu BUY | BBCA | 26 Okt | HOLD (0,00%) | 27 Okt @ 4.940 | 29 Okt @ 4.940 | 0,9960 | −0,40% |
| 116 | Selalu BUY | BBCA | 29 Okt | SELL (−2,02%) | 30 Okt @ 4.900 | 3 Nov @ 4.840 | 0,9838 | −1,62% |
| 117 | Selalu BUY | BBCA | 3 Nov | BUY (+7,44%) | 4 Nov @ 4.840 | 6 Nov @ 5.200 | 1,0701 | +7,01% |
| 118 | Selalu BUY | BBCA | 9 Nov | BUY (+2,82%) | 10 Nov @ 5.325 | 12 Nov @ 5.475 | 1,0241 | +2,41% |
| 119 | Selalu BUY | BBCA | 12 Nov | HOLD (+0,46%) | 13 Nov @ 5.475 | 17 Nov @ 5.500 | 1,0006 | +0,06% |
| 120 | Selalu BUY | BBCA | 17 Nov | HOLD (+0,91%) | 18 Nov @ 5.600 | 20 Nov @ 5.550 | 0,9871 | −1,29% |
| 121 | Selalu BUY | BBCA | 20 Nov | BUY (+4,96%) | 23 Nov @ 5.475 | 25 Nov @ 5.825 | 1,0597 | +5,97% |
| 122 | Selalu BUY | BBRI | 26 Okt | SELL (−3,44%) | 27 Okt @ 2.860 | 29 Okt @ 2.810 | 0,9786 | −2,14% |
| 123 | Selalu BUY | BBRI | 29 Okt | SELL (−5,34%) | 30 Okt @ 2.800 | 3 Nov @ 2.660 | 0,9462 | −5,38% |
| 124 | Selalu BUY | BBRI | 3 Nov | BUY (+5,64%) | 4 Nov @ 2.660 | 6 Nov @ 2.810 | 1,0522 | +5,22% |
| 125 | Selalu BUY | BBRI | 9 Nov | BUY (+7,45%) | 10 Nov @ 2.830 | 12 Nov @ 3.030 | 1,0664 | +6,64% |
| 126 | Selalu BUY | BBRI | 12 Nov | BUY (+2,31%) | 13 Nov @ 3.030 | 17 Nov @ 3.100 | 1,0190 | +1,90% |
| 127 | Selalu BUY | BBRI | 17 Nov | HOLD (−0,65%) | 18 Nov @ 3.110 | 20 Nov @ 3.080 | 0,9864 | −1,36% |
| 128 | Selalu BUY | BBRI | 20 Nov | HOLD (−0,32%) | 23 Nov @ 3.060 | 25 Nov @ 3.070 | 0,9993 | −0,07% |
| 129 | Selalu BUY | BMRI | 26 Okt | SELL (−4,86%) | 27 Okt @ 3.880 | 29 Okt @ 3.720 | 0,9549 | −4,51% |
| 130 | Selalu BUY | BMRI | 29 Okt | SELL (−3,49%) | 30 Okt @ 3.710 | 3 Nov @ 3.590 | 0,9638 | −3,62% |
| 131 | Selalu BUY | BMRI | 3 Nov | BUY (+3,06%) | 4 Nov @ 3.570 | 6 Nov @ 3.700 | 1,0323 | +3,23% |
| 132 | Selalu BUY | BMRI | 9 Nov | BUY (+4,85%) | 10 Nov @ 3.720 | 12 Nov @ 3.890 | 1,0415 | +4,15% |
| 133 | Selalu BUY | BMRI | 12 Nov | HOLD (+1,29%) | 13 Nov @ 3.890 | 17 Nov @ 3.940 | 1,0088 | +0,88% |
| 134 | Selalu BUY | BMRI | 17 Nov | HOLD (−1,27%) | 18 Nov @ 3.960 | 20 Nov @ 3.890 | 0,9784 | −2,16% |
| 135 | Selalu BUY | BMRI | 20 Nov | BUY (+2,83%) | 23 Nov @ 3.850 | 25 Nov @ 4.000 | 1,0348 | +3,48% |
| 136 | Selalu BUY | BBNI | 26 Okt | SELL (−6,63%) | 27 Okt @ 3.460 | 29 Okt @ 3.240 | 0,9327 | −6,73% |
| 137 | Selalu BUY | BBNI | 29 Okt | HOLD (−1,23%) | 30 Okt @ 3.250 | 3 Nov @ 3.200 | 0,9807 | −1,93% |
| 138 | Selalu BUY | BBNI | 3 Nov | BUY (+6,25%) | 4 Nov @ 3.190 | 6 Nov @ 3.400 | 1,0616 | +6,16% |
| 139 | Selalu BUY | BBNI | 9 Nov | BUY (+2,66%) | 10 Nov @ 3.400 | 12 Nov @ 3.470 | 1,0165 | +1,65% |
| 140 | Selalu BUY | BBNI | 12 Nov | BUY (+4,90%) | 13 Nov @ 3.480 | 17 Nov @ 3.640 | 1,0418 | +4,18% |
| 141 | Selalu BUY | BBNI | 17 Nov | SELL (−2,20%) | 18 Nov @ 3.640 | 20 Nov @ 3.560 | 0,9741 | −2,59% |
| 142 | Selalu BUY | BBNI | 20 Nov | HOLD (+0,56%) | 23 Nov @ 3.550 | 25 Nov @ 3.580 | 1,0044 | +0,44% |

## Simulasi 1, horizon T+4

Beli di harga buka T+1, jual di harga tutup T+4.

| No | Strategi | Bank | Sinyal | Label T+4 (return T ke T+4) | Beli (harga buka) | Jual (harga tutup) | Faktor | Return |
|---:|---|---|---|---|---|---|---:|---:|
| 1 | Claude A (agen + berita) | BBCA | 4 Nov | BUY (+7,51%) | 5 Nov @ 5.050 | 10 Nov @ 5.300 | 1,0453 | +4,53% |
| 2 | Claude A (agen + berita) | BBCA | 10 Nov | BUY (+5,66%) | 11 Nov @ 5.350 | 16 Nov @ 5.600 | 1,0425 | +4,25% |
| 3 | Claude A (agen + berita) | BBCA | 17 Nov | BUY (+3,18%) | 18 Nov @ 5.600 | 23 Nov @ 5.675 | 1,0093 | +0,93% |
| 4 | Claude A (agen + berita) | BBRI | 4 Nov | BUY (+4,83%) | 5 Nov @ 2.760 | 10 Nov @ 2.820 | 1,0177 | +1,77% |
| 5 | Claude A (agen + berita) | BBRI | 12 Nov | HOLD (+0,33%) | 13 Nov @ 3.030 | 18 Nov @ 3.040 | 0,9993 | −0,07% |
| 6 | Claude A (agen + berita) | BBRI | 19 Nov | HOLD (−0,65%) | 20 Nov @ 3.060 | 25 Nov @ 3.070 | 0,9993 | −0,07% |
| 7 | Claude A (agen + berita) | BMRI | 26 Okt | SELL (−4,86%) | 27 Okt @ 3.880 | 30 Okt @ 3.720 | 0,9549 | −4,51% |
| 8 | Claude A (agen + berita) | BMRI | 10 Nov | BUY (+4,00%) | 11 Nov @ 3.760 | 16 Nov @ 3.900 | 1,0331 | +3,31% |
| 9 | Claude A (agen + berita) | BMRI | 16 Nov | HOLD (−0,26%) | 17 Nov @ 3.900 | 20 Nov @ 3.890 | 0,9935 | −0,65% |
| 10 | Claude A (agen + berita) | BBNI | 26 Okt | SELL (−4,32%) | 27 Okt @ 3.460 | 30 Okt @ 3.320 | 0,9557 | −4,43% |
| 11 | Claude A (agen + berita) | BBNI | 9 Nov | BUY (+4,44%) | 10 Nov @ 3.400 | 13 Nov @ 3.530 | 1,0341 | +3,41% |
| 12 | Claude A (agen + berita) | BBNI | 13 Nov | HOLD (+1,42%) | 16 Nov @ 3.530 | 19 Nov @ 3.580 | 1,0101 | +1,01% |
| 13 | Claude A (agen + berita) | BBNI | 19 Nov | HOLD (0,00%) | 20 Nov @ 3.570 | 25 Nov @ 3.580 | 0,9988 | −0,12% |
| 14 | DeepSeek A (agen + berita) | BBCA | 26 Okt | HOLD (+0,81%) | 27 Okt @ 4.940 | 30 Okt @ 4.980 | 1,0041 | +0,41% |
| 15 | DeepSeek A (agen + berita) | BBCA | 3 Nov | BUY (+10,02%) | 4 Nov @ 4.840 | 9 Nov @ 5.325 | 1,0958 | +9,58% |
| 16 | DeepSeek A (agen + berita) | BBCA | 9 Nov | BUY (+3,29%) | 10 Nov @ 5.325 | 13 Nov @ 5.500 | 1,0287 | +2,87% |
| 17 | DeepSeek A (agen + berita) | BBCA | 13 Nov | BUY (+2,73%) | 16 Nov @ 5.500 | 19 Nov @ 5.650 | 1,0232 | +2,32% |
| 18 | DeepSeek A (agen + berita) | BBCA | 20 Nov | BUY (+6,31%) | 23 Nov @ 5.475 | 26 Nov @ 5.900 | 1,0733 | +7,33% |
| 19 | DeepSeek A (agen + berita) | BBRI | 12 Nov | HOLD (+0,33%) | 13 Nov @ 3.030 | 18 Nov @ 3.040 | 0,9993 | −0,07% |
| 20 | DeepSeek A (agen + berita) | BBRI | 19 Nov | HOLD (−0,65%) | 20 Nov @ 3.060 | 25 Nov @ 3.070 | 0,9993 | −0,07% |
| 21 | DeepSeek A (agen + berita) | BMRI | 5 Nov | BUY (+4,43%) | 6 Nov @ 3.580 | 11 Nov @ 3.770 | 1,0489 | +4,89% |
| 22 | DeepSeek A (agen + berita) | BMRI | 12 Nov | HOLD (+0,77%) | 13 Nov @ 3.890 | 18 Nov @ 3.920 | 1,0037 | +0,37% |
| 23 | DeepSeek A (agen + berita) | BMRI | 19 Nov | BUY (+2,30%) | 20 Nov @ 3.890 | 25 Nov @ 4.000 | 1,0242 | +2,42% |
| 24 | DeepSeek A (agen + berita) | BBNI | 5 Nov | HOLD (+1,51%) | 6 Nov @ 3.290 | 11 Nov @ 3.370 | 1,0202 | +2,02% |
| 25 | DeepSeek A (agen + berita) | BBNI | 16 Nov | HOLD (−1,11%) | 17 Nov @ 3.600 | 20 Nov @ 3.560 | 0,9849 | −1,51% |
| 26 | DeepSeek A (agen + berita) | BBNI | 20 Nov | HOLD (+0,56%) | 23 Nov @ 3.550 | 26 Nov @ 3.580 | 1,0044 | +0,44% |
| 27 | Claude B (agen tanpa berita) | BBCA | 11 Nov | BUY (+3,29%) | 12 Nov @ 5.325 | 17 Nov @ 5.500 | 1,0287 | +2,87% |
| 28 | Claude B (agen tanpa berita) | BBCA | 17 Nov | BUY (+3,18%) | 18 Nov @ 5.600 | 23 Nov @ 5.675 | 1,0093 | +0,93% |
| 29 | Claude B (agen tanpa berita) | BBRI | 12 Nov | HOLD (+0,33%) | 13 Nov @ 3.030 | 18 Nov @ 3.040 | 0,9993 | −0,07% |
| 30 | Claude B (agen tanpa berita) | BBRI | 18 Nov | HOLD (+1,97%) | 19 Nov @ 3.040 | 24 Nov @ 3.100 | 1,0157 | +1,57% |
| 31 | Claude B (agen tanpa berita) | BMRI | 16 Nov | HOLD (−0,26%) | 17 Nov @ 3.900 | 20 Nov @ 3.890 | 0,9935 | −0,65% |
| 32 | Claude B (agen tanpa berita) | BBNI | 9 Nov | BUY (+4,44%) | 10 Nov @ 3.400 | 13 Nov @ 3.530 | 1,0341 | +3,41% |
| 33 | Claude B (agen tanpa berita) | BBNI | 13 Nov | HOLD (+1,42%) | 16 Nov @ 3.530 | 19 Nov @ 3.580 | 1,0101 | +1,01% |
| 34 | Claude B (agen tanpa berita) | BBNI | 19 Nov | HOLD (0,00%) | 20 Nov @ 3.570 | 25 Nov @ 3.580 | 0,9988 | −0,12% |
| 35 | DeepSeek B (agen tanpa berita) | BBCA | 26 Okt | HOLD (+0,81%) | 27 Okt @ 4.940 | 30 Okt @ 4.980 | 1,0041 | +0,41% |
| 36 | DeepSeek B (agen tanpa berita) | BBCA | 3 Nov | BUY (+10,02%) | 4 Nov @ 4.840 | 9 Nov @ 5.325 | 1,0958 | +9,58% |
| 37 | DeepSeek B (agen tanpa berita) | BBCA | 13 Nov | BUY (+2,73%) | 16 Nov @ 5.500 | 19 Nov @ 5.650 | 1,0232 | +2,32% |
| 38 | DeepSeek B (agen tanpa berita) | BBRI | 12 Nov | HOLD (+0,33%) | 13 Nov @ 3.030 | 18 Nov @ 3.040 | 0,9993 | −0,07% |
| 39 | DeepSeek B (agen tanpa berita) | BBRI | 18 Nov | HOLD (+1,97%) | 19 Nov @ 3.040 | 24 Nov @ 3.100 | 1,0157 | +1,57% |
| 40 | DeepSeek B (agen tanpa berita) | BMRI | 12 Nov | HOLD (+0,77%) | 13 Nov @ 3.890 | 18 Nov @ 3.920 | 1,0037 | +0,37% |
| 41 | DeepSeek B (agen tanpa berita) | BMRI | 19 Nov | BUY (+2,30%) | 20 Nov @ 3.890 | 25 Nov @ 4.000 | 1,0242 | +2,42% |
| 42 | DeepSeek B (agen tanpa berita) | BBNI | 5 Nov | HOLD (+1,51%) | 6 Nov @ 3.290 | 11 Nov @ 3.370 | 1,0202 | +2,02% |
| 43 | DeepSeek B (agen tanpa berita) | BBNI | 16 Nov | HOLD (−1,11%) | 17 Nov @ 3.600 | 20 Nov @ 3.560 | 0,9849 | −1,51% |
| 44 | DeepSeek B (agen tanpa berita) | BBNI | 20 Nov | HOLD (+0,56%) | 23 Nov @ 3.550 | 26 Nov @ 3.580 | 1,0044 | +0,44% |
| 45 | Claude C (alur tetap) | BBCA | 9 Nov | BUY (+3,29%) | 10 Nov @ 5.325 | 13 Nov @ 5.500 | 1,0287 | +2,87% |
| 46 | Claude C (alur tetap) | BBCA | 13 Nov | BUY (+2,73%) | 16 Nov @ 5.500 | 19 Nov @ 5.650 | 1,0232 | +2,32% |
| 47 | Claude C (alur tetap) | BBCA | 20 Nov | BUY (+6,31%) | 23 Nov @ 5.475 | 26 Nov @ 5.900 | 1,0733 | +7,33% |
| 48 | Claude C (alur tetap) | BBRI | 26 Okt | SELL (−3,78%) | 27 Okt @ 2.860 | 30 Okt @ 2.800 | 0,9751 | −2,49% |
| 49 | Claude C (alur tetap) | BBRI | 12 Nov | HOLD (+0,33%) | 13 Nov @ 3.030 | 18 Nov @ 3.040 | 0,9993 | −0,07% |
| 50 | Claude C (alur tetap) | BBRI | 18 Nov | HOLD (+1,97%) | 19 Nov @ 3.040 | 24 Nov @ 3.100 | 1,0157 | +1,57% |
| 51 | Claude C (alur tetap) | BMRI | 12 Nov | HOLD (+0,77%) | 13 Nov @ 3.890 | 18 Nov @ 3.920 | 1,0037 | +0,37% |
| 52 | Claude C (alur tetap) | BMRI | 19 Nov | BUY (+2,30%) | 20 Nov @ 3.890 | 25 Nov @ 4.000 | 1,0242 | +2,42% |
| 53 | Claude C (alur tetap) | BBNI | 9 Nov | BUY (+4,44%) | 10 Nov @ 3.400 | 13 Nov @ 3.530 | 1,0341 | +3,41% |
| 54 | Claude C (alur tetap) | BBNI | 13 Nov | HOLD (+1,42%) | 16 Nov @ 3.530 | 19 Nov @ 3.580 | 1,0101 | +1,01% |
| 55 | Claude C (alur tetap) | BBNI | 19 Nov | HOLD (0,00%) | 20 Nov @ 3.570 | 25 Nov @ 3.580 | 0,9988 | −0,12% |
| 56 | DeepSeek C (alur tetap) | BBCA | 26 Okt | HOLD (+0,81%) | 27 Okt @ 4.940 | 30 Okt @ 4.980 | 1,0041 | +0,41% |
| 57 | DeepSeek C (alur tetap) | BBCA | 3 Nov | BUY (+10,02%) | 4 Nov @ 4.840 | 9 Nov @ 5.325 | 1,0958 | +9,58% |
| 58 | DeepSeek C (alur tetap) | BBCA | 9 Nov | BUY (+3,29%) | 10 Nov @ 5.325 | 13 Nov @ 5.500 | 1,0287 | +2,87% |
| 59 | DeepSeek C (alur tetap) | BBCA | 13 Nov | BUY (+2,73%) | 16 Nov @ 5.500 | 19 Nov @ 5.650 | 1,0232 | +2,32% |
| 60 | DeepSeek C (alur tetap) | BBCA | 19 Nov | BUY (+3,10%) | 20 Nov @ 5.600 | 25 Nov @ 5.825 | 1,0360 | +3,60% |
| 61 | DeepSeek C (alur tetap) | BBRI | 26 Okt | SELL (−3,78%) | 27 Okt @ 2.860 | 30 Okt @ 2.800 | 0,9751 | −2,49% |
| 62 | DeepSeek C (alur tetap) | BBRI | 30 Okt | SELL (−3,21%) | 2 Nov @ 2.800 | 5 Nov @ 2.710 | 0,9640 | −3,60% |
| 63 | DeepSeek C (alur tetap) | BBRI | 10 Nov | BUY (+9,93%) | 11 Nov @ 2.850 | 16 Nov @ 3.100 | 1,0834 | +8,34% |
| 64 | DeepSeek C (alur tetap) | BBRI | 16 Nov | HOLD (−0,65%) | 17 Nov @ 3.100 | 20 Nov @ 3.080 | 0,9896 | −1,04% |
| 65 | DeepSeek C (alur tetap) | BBRI | 20 Nov | HOLD (0,00%) | 23 Nov @ 3.060 | 26 Nov @ 3.080 | 1,0025 | +0,25% |
| 66 | DeepSeek C (alur tetap) | BMRI | 9 Nov | BUY (+4,85%) | 10 Nov @ 3.720 | 13 Nov @ 3.890 | 1,0415 | +4,15% |
| 67 | DeepSeek C (alur tetap) | BMRI | 13 Nov | HOLD (+0,51%) | 16 Nov @ 3.900 | 19 Nov @ 3.910 | 0,9986 | −0,14% |
| 68 | DeepSeek C (alur tetap) | BMRI | 19 Nov | BUY (+2,30%) | 20 Nov @ 3.890 | 25 Nov @ 4.000 | 1,0242 | +2,42% |
| 69 | DeepSeek C (alur tetap) | BBNI | 26 Okt | SELL (−4,32%) | 27 Okt @ 3.460 | 30 Okt @ 3.320 | 0,9557 | −4,43% |
| 70 | DeepSeek C (alur tetap) | BBNI | 5 Nov | HOLD (+1,51%) | 6 Nov @ 3.290 | 11 Nov @ 3.370 | 1,0202 | +2,02% |
| 71 | DeepSeek C (alur tetap) | BBNI | 16 Nov | HOLD (−1,11%) | 17 Nov @ 3.600 | 20 Nov @ 3.560 | 0,9849 | −1,51% |
| 72 | DeepSeek C (alur tetap) | BBNI | 20 Nov | HOLD (+0,56%) | 23 Nov @ 3.550 | 26 Nov @ 3.580 | 1,0044 | +0,44% |
| 73 | RSI | BBCA | 26 Okt | HOLD (+0,81%) | 27 Okt @ 4.940 | 30 Okt @ 4.980 | 1,0041 | +0,41% |
| 74 | RSI | BBCA | 3 Nov | BUY (+10,02%) | 4 Nov @ 4.840 | 9 Nov @ 5.325 | 1,0958 | +9,58% |
| 75 | Momentum 5 hari | BBCA | 26 Okt | HOLD (+0,81%) | 27 Okt @ 4.940 | 30 Okt @ 4.980 | 1,0041 | +0,41% |
| 76 | Momentum 5 hari | BBCA | 5 Nov | BUY (+3,90%) | 6 Nov @ 5.025 | 11 Nov @ 5.325 | 1,0555 | +5,55% |
| 77 | Momentum 5 hari | BBCA | 11 Nov | BUY (+3,29%) | 12 Nov @ 5.325 | 17 Nov @ 5.500 | 1,0287 | +2,87% |
| 78 | Momentum 5 hari | BBCA | 17 Nov | BUY (+3,18%) | 18 Nov @ 5.600 | 23 Nov @ 5.675 | 1,0093 | +0,93% |
| 79 | Momentum 5 hari | BBRI | 26 Okt | SELL (−3,78%) | 27 Okt @ 2.860 | 30 Okt @ 2.800 | 0,9751 | −2,49% |
| 80 | Momentum 5 hari | BBRI | 10 Nov | BUY (+9,93%) | 11 Nov @ 2.850 | 16 Nov @ 3.100 | 1,0834 | +8,34% |
| 81 | Momentum 5 hari | BBRI | 16 Nov | HOLD (−0,65%) | 17 Nov @ 3.100 | 20 Nov @ 3.080 | 0,9896 | −1,04% |
| 82 | Momentum 5 hari | BMRI | 26 Okt | SELL (−4,86%) | 27 Okt @ 3.880 | 30 Okt @ 3.720 | 0,9549 | −4,51% |
| 83 | Momentum 5 hari | BMRI | 10 Nov | BUY (+4,00%) | 11 Nov @ 3.760 | 16 Nov @ 3.900 | 1,0331 | +3,31% |
| 84 | Momentum 5 hari | BMRI | 16 Nov | HOLD (−0,26%) | 17 Nov @ 3.900 | 20 Nov @ 3.890 | 0,9935 | −0,65% |
| 85 | Momentum 5 hari | BBNI | 26 Okt | SELL (−4,32%) | 27 Okt @ 3.460 | 30 Okt @ 3.320 | 0,9557 | −4,43% |
| 86 | Momentum 5 hari | BBNI | 5 Nov | HOLD (+1,51%) | 6 Nov @ 3.290 | 11 Nov @ 3.370 | 1,0202 | +2,02% |
| 87 | Momentum 5 hari | BBNI | 11 Nov | BUY (+8,01%) | 12 Nov @ 3.390 | 17 Nov @ 3.640 | 1,0695 | +6,95% |
| 88 | Momentum 5 hari | BBNI | 17 Nov | SELL (−2,75%) | 18 Nov @ 3.640 | 23 Nov @ 3.540 | 0,9686 | −3,14% |
| 89 | Selalu BUY | BBCA | 26 Okt | HOLD (+0,81%) | 27 Okt @ 4.940 | 30 Okt @ 4.980 | 1,0041 | +0,41% |
| 90 | Selalu BUY | BBCA | 30 Okt | BUY (+2,91%) | 2 Nov @ 5.025 | 5 Nov @ 5.125 | 1,0158 | +1,58% |
| 91 | Selalu BUY | BBCA | 5 Nov | BUY (+3,90%) | 6 Nov @ 5.025 | 11 Nov @ 5.325 | 1,0555 | +5,55% |
| 92 | Selalu BUY | BBCA | 11 Nov | BUY (+3,29%) | 12 Nov @ 5.325 | 17 Nov @ 5.500 | 1,0287 | +2,87% |
| 93 | Selalu BUY | BBCA | 17 Nov | BUY (+3,18%) | 18 Nov @ 5.600 | 23 Nov @ 5.675 | 1,0093 | +0,93% |
| 94 | Selalu BUY | BBCA | 23 Nov | BUY (+5,73%) | 24 Nov @ 5.775 | 27 Nov @ 6.000 | 1,0348 | +3,48% |
| 95 | Selalu BUY | BBRI | 26 Okt | SELL (−3,78%) | 27 Okt @ 2.860 | 30 Okt @ 2.800 | 0,9751 | −2,49% |
| 96 | Selalu BUY | BBRI | 30 Okt | SELL (−3,21%) | 2 Nov @ 2.800 | 5 Nov @ 2.710 | 0,9640 | −3,60% |
| 97 | Selalu BUY | BBRI | 5 Nov | BUY (+5,54%) | 6 Nov @ 2.710 | 11 Nov @ 2.860 | 1,0511 | +5,11% |
| 98 | Selalu BUY | BBRI | 11 Nov | BUY (+8,39%) | 12 Nov @ 2.860 | 17 Nov @ 3.100 | 1,0796 | +7,96% |
| 99 | Selalu BUY | BBRI | 17 Nov | HOLD (−0,97%) | 18 Nov @ 3.110 | 23 Nov @ 3.070 | 0,9832 | −1,68% |
| 100 | Selalu BUY | BBRI | 23 Nov | HOLD (+0,98%) | 24 Nov @ 3.110 | 27 Nov @ 3.100 | 0,9928 | −0,72% |
| 101 | Selalu BUY | BMRI | 26 Okt | SELL (−4,86%) | 27 Okt @ 3.880 | 30 Okt @ 3.720 | 0,9549 | −4,51% |
| 102 | Selalu BUY | BMRI | 30 Okt | SELL (−2,96%) | 2 Nov @ 3.720 | 5 Nov @ 3.610 | 0,9666 | −3,34% |
| 103 | Selalu BUY | BMRI | 5 Nov | BUY (+4,43%) | 6 Nov @ 3.580 | 11 Nov @ 3.770 | 1,0489 | +4,89% |
| 104 | Selalu BUY | BMRI | 11 Nov | BUY (+4,51%) | 12 Nov @ 3.770 | 17 Nov @ 3.940 | 1,0409 | +4,09% |
| 105 | Selalu BUY | BMRI | 17 Nov | HOLD (−1,52%) | 18 Nov @ 3.960 | 23 Nov @ 3.880 | 0,9759 | −2,41% |
| 106 | Selalu BUY | BMRI | 23 Nov | BUY (+3,61%) | 24 Nov @ 3.940 | 27 Nov @ 4.020 | 1,0162 | +1,62% |
| 107 | Selalu BUY | BBNI | 26 Okt | SELL (−4,32%) | 27 Okt @ 3.460 | 30 Okt @ 3.320 | 0,9557 | −4,43% |
| 108 | Selalu BUY | BBNI | 30 Okt | HOLD (0,00%) | 2 Nov @ 3.340 | 5 Nov @ 3.320 | 0,9900 | −1,00% |
| 109 | Selalu BUY | BBNI | 5 Nov | HOLD (+1,51%) | 6 Nov @ 3.290 | 11 Nov @ 3.370 | 1,0202 | +2,02% |
| 110 | Selalu BUY | BBNI | 11 Nov | BUY (+8,01%) | 12 Nov @ 3.390 | 17 Nov @ 3.640 | 1,0695 | +6,95% |
| 111 | Selalu BUY | BBNI | 17 Nov | SELL (−2,75%) | 18 Nov @ 3.640 | 23 Nov @ 3.540 | 0,9686 | −3,14% |
| 112 | Selalu BUY | BBNI | 23 Nov | HOLD (+1,98%) | 24 Nov @ 3.580 | 27 Nov @ 3.610 | 1,0044 | +0,44% |

## Simulasi 2, ikut sinyal

Beli dan jual di harga buka hari bursa berikutnya; posisi yang tersisa dijual di harga tutup 27 Nov (tanda tutup).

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
