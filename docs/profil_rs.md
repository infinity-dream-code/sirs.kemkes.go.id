# Data Profil RS

[← Kembali ke README](../README.md)

Tabel profil setiap rumah sakit dari halaman profil RS di SIRS, tarikan 12–13 Oktober 2026 (`data/tarikan_2026-10-12/mentah/data_profil_rs.csv`).

> Berkas mentah ini **tidak dipublikasikan** karena memuat nama direktur, alamat, dan nomor telepon rumah sakit. Kolom yang dipakai analisis tersedia di `data_bersih.csv` (lihat [fitur.md](fitur.md)).

---

## Struktur kolom

| Kolom | Isi | Kosong (dari 3.322 RS) |
|---|---|---|
| `kode_rs` | Kode unik RS (7 digit) | 0 |
| `nama_rs` | Nama rumah sakit | 0 |
| `jenis` | Jenis RS (16 jenis, lihat di bawah) | 0 |
| `kelas` | Kelas RS menurut SIRS | 0 |
| `status_blu` | BLU, BLUD, atau Non BLU/BLUD | 0 |
| `kepemilikan` | Pemilik RS (19 kategori) | 0 |
| `direktur` | Nama direktur | 0 |
| `alamat` | Alamat | 0 |
| `telepon` | Nomor telepon | 39 |
| `luas_tanah` | Luas tanah, ditulis bebas (misalnya "3880 m2" atau "48.991,7"), sehingga 824 nilai tidak terbaca sebagai angka | 8 |
| `luas_bangunan` | Luas bangunan, ditulis bebas, sehingga 1.036 nilai tidak terbaca sebagai angka | 15 |
| `akreditasi` | Status akreditasi | 3.322 (semua) |
| `provinsi` | Provinsi | 3.322 (semua)* |
| `kabkota` | Kabupaten atau kota | 3.322 (semua)* |
| `kecamatan` | Kecamatan | 3.322 (semua) |
| `lat`, `lon` | Koordinat | 3.322 (semua) |

\* Halaman profil RS di SIRS tidak lagi memuat provinsi dan kabupaten/kota. `scripts/olah_tarikan.py` mengisinya dari daftar RS pada rekap SIRS, sehingga di `fitur.csv` dan `data_bersih.csv` kedua kolom ini terisi lengkap.

---

## Jenis RS

| Jenis | Jumlah |
|---|---|
| Rumah Sakit Umum | 2.823 |
| Rumah Sakit Khusus Ibu dan Anak | 298 |
| Rumah Sakit Khusus Jiwa | 42 |
| Rumah Sakit Khusus Mata | 42 |
| Rumah Sakit Khusus Gigi dan Mulut | 36 |
| Rumah Sakit Khusus Bedah | 31 |
| Rumah Sakit Khusus Jantung | 13 |
| Rumah Sakit Khusus Paru | 9 |
| Rumah Sakit Khusus Orthopedi | 8 |
| RS Kapal/Bergerak | 5 |
| Rumah Sakit Khusus THT-KL | 4 |
| Rumah Sakit Khusus Kanker | 4 |
| Rumah Sakit Khusus Ginjal | 2 |
| Rumah Sakit Khusus Otak | 2 |
| Rumah Sakit Khusus Infeksi | 2 |
| Rumah Sakit Ketergantungan Obat | 1 |
| **Jumlah** | **3.322** |

---

## Kelas RS

| Kelas | SIRS 12 Okt 2026 (3.322 RS) | Data bersih (3.310 RS) |
|---|---|---|
| A | 86 | 86 |
| B | 452 | 452 |
| C | 1.822 | 1.819 (54,95%) |
| D | 871 | 867 |
| D PRATAMA | 85 | 81 |
| Non Kelas | 5 | 4 |
| Belum Ditetapkan | 1 | 1 |

- Selisihnya berasal dari 12 RS yang dibuang karena semua fiturnya bernilai nol.
- Kelas tidak menjadi masukan analisis dan hanya dipakai untuk menafsirkan segmen.
- Permenkes 6 Tahun 2026 mengganti klasifikasi kelas, tetapi saat data ditarik SIRS masih memuat kelas A sampai D.

---

## Status BLU dan kepemilikan

| Status BLU | Jumlah |
|---|---|
| Non BLU/BLUD | 2.411 |
| BLUD | 751 |
| BLU | 160 |

| Kepemilikan (12 terbanyak dari 19) | Jumlah |
|---|---|
| SWASTA/LAINNYA | 946 |
| Pemkab | 697 |
| Perusahaan | 534 |
| Organisasi Sosial | 292 |
| Pemprop | 155 |
| Pemkot | 124 |
| Organisasi Islam | 124 |
| TNI AD | 78 |
| Perorangan | 74 |
| POLRI | 59 |
| Kementerian Lain | 50 |
| Organisasi Katholik | 46 |
| 7 kategori lain | 143 |
