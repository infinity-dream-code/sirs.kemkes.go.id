# Jalur B: Autoencoder

[← Kembali ke README](../README.md)

*Autoencoder* adalah jaringan saraf tiruan yang dilatih menyalin masukannya ke keluaran melalui lapisan tengah yang sempit (*bottleneck*).
- **Encoder** memampatkan 470 fitur satu RS menjadi 35 angka.
- **Decoder** membangun kembali 470 fitur dari 35 angka itu.
- Setelah dilatih, hanya encoder yang dipakai. Ke-35 angka (kode laten) setiap RS menjadi masukan K-Means, setara dengan 35 skor faktor EFA.

Notebook: [`Skripsi/02_autoencoder.ipynb`](../Skripsi/02_autoencoder.ipynb) (±3,5 menit di CPU, termasuk uji varian). Data: tarikan SIRS 12–13 Oktober 2026, 3.310 RS.

Agar perbandingan dengan EFA adil:
1. **Fitur masukan sama.** Definisi domain disalin dari `01_efa.ipynb`, dan notebook memastikan himpunan 470 fiturnya identik dengan `skripsi_efa_fitur.csv`.
2. **Dimensi representasi sama.** *Bottleneck* berukuran 35, sama dengan jumlah faktor EFA.
3. **Perlakuan setelahnya sama.** Kedua representasi masuk ke protokol K-Means yang identik di `03_kmeans.ipynb`.

---

## Arsitektur

```
470 → 256 → 128 → 35 → 128 → 256 → 470
      └── encoder ──┘   └──── decoder ────┘
```

- Lapisan tersembunyi: `Linear → BatchNorm1d → LeakyReLU(0,1)`.
- *Bottleneck* berupa lapisan linear tanpa aktivasi, sehingga rentang kode laten tidak dibatasi, mirip skor faktor.
- Lapisan keluaran linear.
- Jumlah parameter **317.945**: 316.409 bobot dan bias lapisan `Linear` + 1.536 parameter `BatchNorm1d`.

## Data latih dan standardisasi

- **Pembagian data:** acak sederhana dengan seed 42, yaitu 2.979 RS latih (90%) dan 331 RS validasi (10%), tanpa memperhatikan kelas atau jenis RS. Pembagian dibuat sekali dan dipakai sama untuk kelima seed.
- **Standardisasi z-score** (`StandardScaler`) memakai rata-rata dan simpangan baku **data latih saja**. Parameter yang sama dipakai untuk data validasi dan seluruh RS, sehingga tidak ada kebocoran informasi dari data validasi.
- Satu kolom bernilai konstan (semuanya nol) pada data latih, yaitu `sdm_dokter_gigi_spesialis_patologi_mulut_dan_maksilofa`. Nilainya hanya terisi di 1 RS, dan RS itu kebetulan masuk data validasi.
- Data sangat jarang: 81,2% sel bernilai nol, 255 kolom bernilai nol pada lebih dari 90% RS, dan nilai |z| tertinggi 85,7.

## Pelatihan

| Pengaturan | Nilai |
|---|---|
| *Loss* | MSE (galat kuadrat rata-rata rekonstruksi) |
| *Optimizer* | Adam, *learning rate* 0,001, *weight decay* 0,00001 |
| Penurun *learning rate* | `ReduceLROnPlateau`, faktor 0,5, kesabaran 15 epoch |
| Ukuran *batch* | 128 |
| *Gradient clipping* | norma maksimum 1,0 (data berekor panjang) |
| Epoch maksimum | 400 |
| *Early stopping* | berhenti bila MSE validasi tidak membaik (minimal 0,00001) selama 40 epoch; bobot terbaik dipulihkan |
| Seed inisialisasi bobot | 42, 0, 1, 7, 21 (seed 42 = model utama) |

Bobot awal *autoencoder* acak, sehingga hasilnya dilaporkan sebagai rata-rata dan simpangan baku lima seed. EFA bersifat deterministik, jadi cukup dijalankan sekali.

---

## Hasil rekonstruksi

| Seed | Epoch terbaik / berhenti | MSE validasi | MSE seluruh data | R² seluruh data |
|---|---|---|---|---|
| 42 | 115 / 155 | 0,5680 | 0,3022 | 0,699 |
| 0 | 132 / 172 | 0,5565 | 0,2946 | 0,707 |
| 1 | 117 / 157 | 0,5692 | 0,3183 | 0,683 |
| 7 | 94 / 134 | 0,5696 | 0,3197 | 0,682 |
| 21 | 134 / 174 | 0,5625 | 0,2947 | 0,707 |
| **Rata-rata** | | **0,5652 ± 0,0056** | **0,3059** | **0,696** |
| PCA-35 (pembanding) | | 0,6057 | 0,4721 | 0,530 |

Cara membaca:
- Perbandingan yang adil adalah **MSE validasi**, yaitu pada 10% RS yang tidak dipakai untuk melatih. PCA-35 pembanding juga hanya dilatih pada data latih.
- MSE seluruh data lebih rendah karena 90% RS ikut dipakai melatih jaringan dengan ratusan ribu parameter. Angka itu bukan bukti rekonstruksi yang lebih baik.
- R² = 1 − MSE / variansi total, dibaca sebagai porsi variansi yang berhasil direkonstruksi.
- PCA-35 hanya **uji kewajaran**. *Autoencoder* linear setara dengan PCA, sehingga *autoencoder* yang sehat seharusnya paling tidak menyamai galat PCA dengan dimensi yang sama. PCA tidak termasuk perbandingan penelitian.
- Rekonstruksi bukan tujuan utama. Yang dinilai adalah kualitas segmentasi pada tahap K-Means.

Pemeriksaan kode laten model utama (seed 42):
- simpangan baku per dimensi: minimum 0,649, median 0,751, maksimum 1,249;
- tidak ada dimensi "mati" (simpangan baku < 0,01): 0 dari 35;
- rata-rata |korelasi| antardimensi 0,138.

## Uji kewajaran varian arsitektur

Setiap varian mengubah satu hal dari arsitektur dasar (256-128 tanpa BatchNorm), memakai seed 42, dan dinilai dengan MSE validasi.

| Varian | MSE validasi | Epoch terbaik |
|---|---|---|
| PCA-35 (pembanding) | 0,6057 | – |
| Dasar 256-128, tanpa BatchNorm | 0,5883 | 77 |
| **Dasar + BatchNorm (dipakai)** | **0,5680** | 115 |
| Dasar + *dropout* 0,1 (tanpa BatchNorm) | 0,5648 | 274 |
| Lebih lebar 512-256 (tanpa BatchNorm) | 0,5658 | 58 |
| Lebih dalam 256-128-64 (tanpa BatchNorm) | 0,6621 | 54 |

- Ini uji kewajaran, bukan pencarian hiperparameter menyeluruh.
- Arsitektur yang dipakai **tidak** dapat disebut "terbaik". Varian *dropout* 0,1 dan varian lebih lebar sedikit lebih rendah MSE-nya, tetapi selisihnya lebih kecil daripada simpangan baku antar-seed (0,0056).
- Varian yang lebih dalam jelas lebih buruk, bahkan lebih buruk daripada PCA-35.

---

## Keluaran

| Berkas | Isi |
|---|---|
| `data/tarikan_2026-10-12/hasil/skripsi_laten_ae.csv` | 3.310 × 42: 7 kolom identitas + `laten_ae_1` sampai `laten_ae_35` (model utama, seed 42) |
| `data/tarikan_2026-10-12/hasil/skripsi_laten_ae_semua_seed.npz` | Kode laten kelima seed, dengan kunci `kode_rs`, `seed_42`, `seed_0`, `seed_1`, `seed_7`, `seed_21` (masing-masing 3.310 × 35) |
| `output/tarikan_2026-10-12/skripsi_ae_model_seed42.pt` | Bobot model utama, parameter standardisasi (dari data latih), indeks data validasi, dan konfigurasi |
| `output/tarikan_2026-10-12/skripsi_ae_pembagian_data.csv` | Peran setiap RS: `latih` atau `validasi` |
| `output/tarikan_2026-10-12/skripsi_ae_fitur_masukan.csv` | Daftar 470 fitur masukan |
| `output/tarikan_2026-10-12/skripsi_ae_rekonstruksi.csv` | Tabel hasil rekonstruksi di atas |
| `output/tarikan_2026-10-12/skripsi_ae_uji_varian.csv` | Tabel uji varian di atas |
| `output/tarikan_2026-10-12/skripsi_ae_kurva_belajar.png` | Kurva MSE latih dan validasi (seed 42) |

Contoh membaca kode laten semua seed:

```python
import numpy as np

z = np.load("data/tarikan_2026-10-12/hasil/skripsi_laten_ae_semua_seed.npz")
print(z.files)            # ['kode_rs', 'seed_42', 'seed_0', 'seed_1', 'seed_7', 'seed_21']
print(z["seed_0"].shape)  # (3310, 35)
```
