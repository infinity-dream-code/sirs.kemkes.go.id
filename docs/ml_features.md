# ML Features

[← Kembali ke README](../README.md)

---

## 1. data_ml_features.csv

Dataset wide-format hasil merge semua data mentah. Setiap baris = 1 RS.

| Keterangan | Nilai |
|------------|-------|
| Jumlah RS | **3.304** |
| Jumlah kolom | **802** |
| Status | Belum dibersihkan |
| Ukuran file | ~10.6 MB |

### Komposisi Kolom

| Kelompok | Jumlah Kolom | Deskripsi |
|----------|-------------|-----------|
| Profil dasar | 17 | Nama, jenis, kelas, kepemilikan, luas, dll |
| Agregat (`total_*`) | 3 | `total_tt`, `total_layanan`, `total_sdm` |
| Tempat Tidur (`tt_*`) | 32 | Jumlah TT per tipe |
| Layanan (`layan_*`) | 316 | Binary 1/0 per jenis layanan |
| SDM per jenis (`sdm_*`) | 391 | Jumlah per jenis tenaga |
| SDM per grup (`grpsdm_*`) | 43 | Jumlah per grup tenaga |

### Missing Values (Sebelum Cleaning)

| Kolom | Missing | % | Solusi |
|-------|---------|---|--------|
| `lon`, `lat`, `akreditasi`, `kecamatan` | 3.304 | 100% | ❌ Drop |
| `luas_bangunan` | 1.074 | 32.5% | ❌ Drop |
| `luas_tanah` | 850 | 25.7% | ❌ Drop |
| `telepon` | 37 | 1.1% | ❌ Drop (bukan fitur ML) |
| `direktur` | 1 | 0.03% | ❌ Drop (bukan fitur ML) |
| `provinsi`, `kabkota` | 1 | 0.03% | ✅ Diisi manual |

---

## 2. data_ml_clean.csv

Dataset bersih hasil EDA & cleaning, siap untuk clustering/segmentasi.

| Keterangan | Nilai |
|------------|-------|
| Jumlah RS | **3.292** |
| Jumlah kolom | **792** |
| Fitur untuk clustering | **785** |
| Missing values | **0** |
| Duplikat | **0** |
| Status | ✅ Siap clustering |

### Proses Cleaning

| Tahap | Detail |
|-------|--------|
| Drop 6 kolom kosong/missing | `lon`, `lat`, `akreditasi`, `kecamatan` (100% kosong), `luas_tanah`, `luas_bangunan` (25-32% missing + nilai negatif) |
| Drop 4 kolom info RS | `nama_rs`, `direktur`, `alamat`, `telepon` (bukan fitur ML) |
| Drop 12 RS | RS dengan semua fitur numerik = 0 (tidak ada data sama sekali) |
| Isi manual 1 RS | RS Ibu dan Anak Metro Hospitals Kebon Jeruk → provinsi: DKI Jakarta, kabkota: Kota Jakarta Barat |
| Konversi tipe data | Semua fitur dikonversi ke `float64` |
| Scaling | `RobustScaler` — tahan terhadap outlier |

### Komposisi Fitur Clustering

| Kelompok Fitur | Jumlah | Deskripsi |
|----------------|--------|-----------|
| Agregat (`total_*`) | 3 | Total TT, Layanan, SDM per RS |
| Tempat Tidur (`tt_*`) | 32 | Jumlah TT per tipe |
| Layanan (`layan_*`) | 316 | Binary 1/0 per jenis layanan |
| SDM per jenis (`sdm_*`) | 391 | Jumlah per jenis tenaga |
| SDM per grup (`grpsdm_*`) | 43 | Jumlah per grup tenaga |
| **Total** | **785** | |

### Perbandingan Sebelum & Sesudah Cleaning

| Tahap | Jumlah RS | Jumlah Kolom |
|-------|-----------|--------------|
| Sebelum cleaning | 3.304 | 802 |
| Setelah drop kolom | 3.304 | 792 |
| Setelah drop RS kosong | **3.292** | **792** |

### Kolom Identitas (Tidak Dipakai Clustering)

| Kolom | Keterangan |
|-------|------------|
| `kode_rs` | Kode unik RS |
| `jenis` | Jenis RS |
| `kelas` | Kelas RS |
| `status_blu` | Status BLU/BLUD |
| `kepemilikan` | Pemilik RS |
| `provinsi` | Provinsi |
| `kabkota` | Kabupaten/Kota |
