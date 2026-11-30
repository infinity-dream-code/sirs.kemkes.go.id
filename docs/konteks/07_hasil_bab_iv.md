# 07 Hasil Resmi untuk BAB IV (data Oktober, notebook dijalankan 30 Okt 2026)

- Semua angka di bawah berasal dari `kode/output/tarikan_2026-10-12/` (awalan `skripsi_`) dan `kode/data/tarikan_2026-10-12/hasil/`.
- **Kutip hanya angka dari berkas ini.** Angka data Mei (3.292 RS, 469 fitur, klaster 1.636/1.362/294) dan angka paper JIKO/JSON sudah usang.
- Angka belum masuk naskah mana pun, karena BAB III sengaja tanpa hasil.

## EFA (`skripsi_efa_*`)
| Domain | Fitur | KMO | Bartlett | Kaiser murni | Faktor dipakai | Variansi kumulatif |
|---|---|---|---|---|---|---|
| SDM | 122 | 0,906 | p < 0,001 | 32 | 10 | 39,45% |
| Layanan | 316 | 0,981 | p < 0,001 | 51 | 10 | 43,65% |
| Kapasitas TT | 32 | 0,807 | p < 0,001 | 10 | 10 | 43,23% |
| Fasilitas penunjang | 14 | 0,836 | p < 0,001 | 3 | 3 | 50,36% |
| Penunjang operasional | 4 | 0,554 | p < 0,001 | 2 | 2 | 30,41% |

**Dibanding paper JUSIN (data Mei):** KMO paper 0,906/0,981/0,784/0,837/0,555. Jumlah faktor sama.

**Catatan:**
- Tidak ada komunalitas yang menyentuh batas 0,995, jadi kasus Heywood di data Mei sudah hilang.
- Pada SDM dan Layanan, 10 faktor adalah **batas kode**, bukan hasil Kaiser.
- KMO penunjang operasional 0,554 tergolong "*miserable*", dan domain ini hanya punya 4 variabel untuk 2 faktor. Keduanya keterbatasan.

**Contoh *loading*** (`skripsi_efa_loading.csv`, domain fasilitas penunjang, 14 kolom → 3 faktor). Nama faktor masih usulan dan belum tertulis di naskah.
- **F1:** radiologi abdomen 0,902, toraks 0,876, anak 0,827, muskuloskeletal 0,698, intervensi 0,520.
- **F2:** radiologi traktus urinarius-genitalia 0,945, traktus digestivus 0,927, neuroradiologi 0,468.
- **F3:** CT scan 0,703, bank darah 0,605, laboratorium mikrobiologi 0,482, radiologi gigi 0,400.
- **Komunalitas:** radiologi abdomen 0,847; laboratorium gizi 0,048 (hampir seluruhnya unik).

## *Autoencoder* (`skripsi_ae_*`)
- 317.945 parameter.
- Data: 81,2% sel nol, 255 fitur berisi lebih dari 90% nol, dan 1 kolom konstan di data latih.

| Seed | Epoch terbaik / berhenti | MSE validasi | MSE seluruh data |
|---|---|---|---|
| 42 (utama) | 115 / 155 | 0,5680 | 0,3022 |
| 0 | 132 / 172 | 0,5565 | 0,2946 |
| 1 | 117 / 157 | 0,5692 | 0,3183 |
| 7 | 94 / 134 | 0,5696 | 0,3197 |
| 21 | 134 / 174 | 0,5625 | 0,2947 |

- Rata-rata MSE validasi **0,565 ± 0,006**. Sebagai pembanding, PCA-35 = 0,606.

**Uji varian** (`skripsi_ae_uji_varian.csv`, seed 42, MSE validasi):

| Varian | MSE validasi |
|---|---|
| PCA-35 | 0,6057 |
| Dasar tanpa BatchNorm | 0,5883 |
| **Dasar + BatchNorm (dipakai)** | 0,5680 |
| *Dropout* 0,1 | **0,5648** |
| Lebar 512-256 | 0,5658 |
| Dalam 256-128-64 | 0,6621 |

- **BatchNorm BUKAN yang terbaik.** Selisihnya lebih kecil dari SD antar-seed (0,0056), jadi jangan klaim "BatchNorm terbaik". Cukup ditulis bahwa arsitektur dasar wajar.

## K-Means (`skripsi_kmeans_*`)
**k terpilih menurut aturan = 3**, untuk EFA dan kelima seed AE.
- Sebenarnya Silhouette tertinggi ada di k = 2 (EFA 0,262; AE seed 42 0,352). k = 2 tersingkir oleh aturan k ≥ 3 yang sudah ditetapkan di BAB III.

**Metrik per k** (dari `skripsi_kmeans_metrik_efa.csv` dan `skripsi_kmeans_metrik_ae_seed42.csv`):

| k | Silhouette EFA | Silhouette AE42 | CH EFA | CH AE42 | DB EFA | DB AE42 |
|---|---|---|---|---|---|---|
| 2 | 0,262 | 0,352 | 281,6 | 463,0 | 3,08 | 2,38 |
| 3 | 0,096 | 0,307 | 229,9 | 424,6 | 3,03 | 2,10 |
| 4 | 0,083 | 0,174 | 207,5 | 349,3 | 2,76 | 2,18 |
| 5 | 0,080 | 0,179 | 192,0 | 302,2 | 2,60 | 2,38 |
| 6 | 0,080 | 0,070 | 183,1 | 269,5 | 2,48 | 2,43 |
| 7 | 0,072 | 0,067 | 175,9 | 241,1 | 2,42 | 2,62 |
| 8 | 0,073 | 0,057 | 169,3 | 220,3 | 2,33 | 2,62 |
| 9 | 0,075 | 0,063 | 159,3 | 202,7 | 2,26 | 2,45 |
| 10 | 0,056 | 0,069 | 151,5 | 189,0 | 2,28 | 2,44 |

- Menurut tabel di atas (AE seed 42 saja), keunggulan AE terkonsentrasi pada k kecil (2–5):
  - pada k ≥ 6, Silhouette keduanya mirip;
  - pada k ≥ 7, DB berpihak ke EFA;
  - CH tetap lebih tinggi pada AE di semua k.
  - Untuk rata-rata 5 seed per k, lihat `skripsi_kmeans_ae_per_seed.csv`.

**Perbandingan utama di k = 3** (`skripsi_kmeans_perbandingan.csv`):

| Metrik | EFA | AE seed 42 | AE 5 seed (rata-rata ± SD) | Selisih / SD |
|---|---|---|---|---|
| Silhouette | 0,096 | 0,307 | 0,264 ± 0,042 | 4,0 |
| Calinski-Harabasz | 229,9 | 424,6 | 439,0 ± 52,2 | 4,0 |
| Davies-Bouldin | 3,03 | 2,10 | 2,11 ± 0,14 | −6,8 |
| Klaster terkecil | 9,4% | 11,6% | 11,6% ± 0,7 | |

**Ruang bersama** (`skripsi_kmeans_ruang_bersama.csv`, 470 fitur asli). AE tetap unggul di kedua bentuk ruang:
- **z-score:** Silhouette 0,072 vs 0,234 ± 0,031; CH 215,8 vs 323,2 ± 10,3; DB 3,37 vs 2,75 ± 0,06.
- ***winsorization* + z-score:** Silhouette 0,085 vs 0,234; CH 281,8 vs 418,8; DB 3,15 vs 2,57.

**Kesesuaian dan stabilitas:**
- **ARI EFA vs AE = 0,31 ± 0,04**, per seed: 0,265 / 0,356 / 0,336 / 0,276 / 0,295. Artinya segmen kedua jalur **berbeda**.
- ARI antar-seed AE rata-rata **0,79** (rentang 0,69–0,87).
- ARI antar-seed K-Means: EFA **0,994**, AE **1,000**.

## Profil segmen (k = 3; median variabel asli; rasio terhadap median seluruh RS)
Median seluruh RS: TT 100, layanan 39, SDM 256.

| Jalur | Klaster | RS (%) | TT | Layanan | SDM |
|---|---|---|---|---|---|
| EFA | 1 | 1.669 (50,4%) | 54 | 26 | 131 |
| EFA | 2 | 1.329 (40,2%) | 134 | 57 | 410 |
| EFA | 3 | 312 (9,4%) | 217 | 122,5 | 756 |
| AE 42 | 1 | 2.412 (72,9%) | 80 | 31 | 188,5 |
| AE 42 | 2 | 513 (15,5%) | 200 | 89 | 614 |
| AE 42 | 3 | 385 (11,6%) | 146 | **141** | 416 |

- **EFA:** gradien ukuran (kecil, sedang, besar).
- **AE:** memunculkan klaster 3 yang **kaya layanan**. TT dan SDM-nya sedang, tetapi layanannya tertinggi (3,6× median). Segmen ini tidak muncul di EFA.

**Komposisi kelas** (`skripsi_kmeans_komposisi_kelas.csv`):
- **EFA:**
  - klaster 1: D 778, C 732, D Pratama 81, B 55, A 18, lain-lain 5;
  - klaster 2: C 1.026, B 200, D 89, A 14;
  - klaster 3: B 197, C 61, A 54.
- **AE 42:**
  - klaster 1: C 1.379, D 798, B 120, D Pratama 81, A 30, lain-lain 4;
  - klaster 2: B 232, C 228, A 40, D 13;
  - klaster 3: C 212, B 100, D 56, A 16, Non Kelas 1.
- Klaster tidak mengikuti kelas. Ini mendukung gagasan bahwa segmen berbasis data adalah pelengkap klasifikasi kelas.

## Interpretabilitas
**Keterlacakan dimensi** (`skripsi_kmeans_keterlacakan.csv`):

| Ukuran | EFA | AE seed 42 | AE 5 seed |
|---|---|---|---|
| Dimensi terlacak (≥ 1 fitur dengan \|nilai\| ≥ 0,40) | **94,3%** (33/35) | 60,0% | 56,6% ± 12,4% |
| Median fitur kuat per dimensi | 5 | 3 | 2,4 |
| Dimensi terlacak yang berasal dari satu domain | 100% | 61,9% | 68,1% ± 11,0% |

***Fidelity* pohon pengganti** (`skripsi_kmeans_fidelity_pohon.csv`): EFA **0,813**, AE seed 42 **0,896**, AE 5 seed **0,880 ± 0,012**. Semua pohon berisi 8 daun dengan kedalaman 3.

**Aturan pohon** (`skripsi_kmeans_aturan_pohon.txt`):
- Pohon EFA bercabang pertama pada `layan_telinga_hidung_tenggorok_kepala_leher`, lalu spesialis jantung, TT kelas III, dan bedah plastik.
- Pohon AE bercabang pertama pada `layan_stroke_dan_cerebro_vaskuler`, lalu jantung koroner dan bedah mulut.

## Kesimpulan sementara (untuk BAB IV/V; diskusikan dulu dengan user)
1. Kedua metode menghasilkan 35 dimensi dari 470 fitur yang sama (rumusan 1).
2. Di k = 3, struktur klaster AE lebih rapat dan terpisah, dengan selisih ≥ 4 SD. Keunggulan ini tetap ada di ruang bersama, tetapi terkonsentrasi pada k kecil (rumusan 2).
3. Segmen kedua metode berbeda (ARI 0,31). Ada trade-off (rumusan 3):
   - **EFA** lebih mudah **ditelusuri** dimensinya (keterlacakan 94% vs 57%) dan lebih stabil;
   - **AE** lebih mudah **dijelaskan** segmennya dengan aturan sederhana (*fidelity* 0,88 vs 0,81) dan memunculkan segmen kaya layanan.
- Jangan menulis klaim polos "AE lebih baik". Laporkan bersama ruang bersama, ARI, stabilitas, dan interpretabilitas, karena metrik internal bergantung pada ruang representasi.

## Gambar siap pakai di `kode/output/tarikan_2026-10-12/`
- `skripsi_efa_scree.png`
- `skripsi_ae_kurva_belajar.png`
- `skripsi_kmeans_evaluasi_k.png`
- `skripsi_kmeans_kurva_perbandingan.png`
- `skripsi_kmeans_ari.png`
- `skripsi_kmeans_pca_scatter.png` (visualisasi 2D saja)
- `skripsi_kmeans_profil_variabel_asli.png`
- `skripsi_kmeans_profil_domain_efa.png`
- `skripsi_kmeans_klaster_per_kelas.png`

Untuk naskah, gambar ini nanti perlu dibuat ulang dalam gaya hitam-merah TNR bila user meminta.
