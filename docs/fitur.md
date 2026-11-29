# fitur.csv dan data_bersih.csv

[← Kembali ke README](../README.md)

Kedua berkas dibuat dari empat tabel mentah (profil, tempat tidur, layanan, SDM) oleh `scripts/olah_tarikan.py`. Lokasinya `data/tarikan_2026-10-12/olahan/`.

| Berkas | Ukuran | Di repo? |
|---|---|---|
| `fitur.csv` | 3.322 RS × 802 kolom | Tidak, karena memuat nama direktur, alamat, dan telepon |
| `data_bersih.csv` | 3.310 RS × 792 kolom | Ya; inilah masukan ketiga notebook |

---

## 1. fitur.csv

Satu baris per RS: 17 kolom profil + 785 fitur numerik. Urutan dan nama 802 kolomnya dibuat persis sama dengan skema tarikan Mei 2026, supaya hasilnya dapat dibandingkan dengan penelitian sebelumnya.

| Kelompok | Awalan | Jumlah kolom | Isi |
|---|---|---|---|
| Profil | – | 17 | Lihat [profil_rs.md](profil_rs.md) |
| Agregat | `total_` | 3 | `total_tt` (jumlah TT), `total_layanan` (jumlah jenis layanan), `total_sdm` (jumlah tenaga) |
| Tempat tidur | `tt_` | 32 | Jumlah TT per jenis |
| Layanan | `layan_` | 316 | Biner, 1 = tersedia |
| SDM per jenis | `sdm_` | 391 | Jumlah tenaga per jenis |
| SDM per grup | `grpsdm_` | 43 | Jumlah tenaga per grup |
| **Jumlah** | | **802** | 17 profil + 785 fitur |

Aturan penamaan kolom fitur:
- Label mentah diubah ke huruf kecil. Spasi, "/", dan "-" masing-masing diganti "_" satu per satu, tidak digabung.
- Panjang nama: layanan dan jenis SDM dipotong 50 karakter, grup SDM 40 karakter, dan jenis TT tidak dipotong.
- Nama jenis SDM yang bentrok setelah dipotong diberi akhiran `_1`, `_2`, dan seterusnya.
- RS yang tidak punya baris di suatu tabel mendapat nilai 0 pada fitur tabel itu.
- Label yang tidak ada di skema 802 kolom (19 label: 18 jenis SDM baru dan 1 jenis TT "ujicoba B") tidak dibuat menjadi kolom, tetapi tetap dihitung di `total_*`. Daftarnya ada di `label_tak_dikenal.csv`.

Kolom kosong sebelum dibersihkan:

| Kolom | Kosong | % | Tindakan |
|---|---|---|---|
| `lon`, `lat`, `akreditasi`, `kecamatan` | 3.322 | 100% | Dibuang |
| `luas_bangunan` | 1.051 | 31,6% | Dibuang (termasuk nilai teks yang tidak terbaca sebagai angka; ada 4 nilai negatif) |
| `luas_tanah` | 832 | 25,0% | Dibuang (termasuk teks seperti "3880 m2" yang tidak terbaca; ada 6 nilai negatif) |
| `telepon` | 39 | 1,2% | Dibuang (bukan fitur) |
| `provinsi`, `kabkota` | 0 | 0% | Dipertahankan sebagai identitas (diisi dari daftar RS pada rekap SIRS) |

---

## 2. data_bersih.csv

| Keterangan | Nilai |
|---|---|
| Jumlah RS | **3.310** |
| Jumlah kolom | **792** = 7 identitas + 785 fitur |
| Nilai kosong | **0** |
| Kode RS ganda | **0** |
| Tipe data fitur | 785 kolom `float64` |

Langkah pembersihan:

| Langkah | Rincian |
|---|---|
| Buang 6 kolom kosong atau tak terpakai | `lon`, `lat`, `akreditasi`, `kecamatan` (kosong semua), `luas_tanah`, `luas_bangunan` (25–32% kosong atau tak terbaca, dan ada nilai negatif) |
| Buang 4 kolom identitas yang bukan fitur | `nama_rs`, `direktur`, `alamat`, `telepon` |
| Ubah fitur ke angka | Nilai fitur yang kosong diisi 0 |
| Buang 12 RS | RS yang semua fiturnya bernilai 0. Daftarnya ada di `rs_dibuang_semua_fitur_nol.csv` |

Perbandingan sebelum dan sesudah:

| Tahap | Jumlah RS | Jumlah kolom |
|---|---|---|
| `fitur.csv` | 3.322 | 802 |
| Setelah 10 kolom dibuang | 3.322 | 792 |
| Setelah 12 RS dibuang (`data_bersih.csv`) | **3.310** | **792** |

Kolom identitas (tidak menjadi masukan analisis):

| Kolom | Isi |
|---|---|
| `kode_rs` | Kode unik RS |
| `jenis` | Jenis RS |
| `kelas` | Kelas RS |
| `status_blu` | Status BLU/BLUD |
| `kepemilikan` | Pemilik RS |
| `provinsi` | Provinsi |
| `kabkota` | Kabupaten atau kota |

---

## 3. Fitur yang dipakai dan penskalaannya

- Dari 785 fitur, yang dipakai analisis hanya **470 fitur unik** dari lima domain. Rinciannya ada di [domain dan angka](domain_dan_angka.md).
- `data_bersih.csv` disimpan **tanpa penskalaan**. Penskalaan dilakukan di setiap notebook:

| Tahap | Penskalaan |
|---|---|
| EFA (`01_efa`) | Matriks korelasi Pearson per domain dari seluruh 3.310 RS (setara data z-score) |
| *Autoencoder* (`02_autoencoder`) | z-score (`StandardScaler`) dengan rata-rata dan simpangan baku dari data latih saja |
| K-Means (`03_kmeans`) | *Winsorization* persentil 1–99 lalu z-score pada 35 dimensi representasi |
| Evaluasi ruang bersama (`03_kmeans`) | z-score, serta *winsorization* + z-score, pada 470 fitur asli |
