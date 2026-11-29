# Data Layanan

[← Kembali ke README](../README.md)

Daftar layanan yang tersedia di setiap RS, tarikan 12–13 Oktober 2026 (`data/tarikan_2026-10-12/mentah/data_layanan.csv`, tidak dipublikasikan bersama data mentah lainnya).

---

## Struktur kolom

| Kolom | Isi |
|---|---|
| `kode_rs` | Kode RS |
| `layanan` | Nama layanan |

---

## Statistik

| Keterangan | Nilai |
|---|---|
| RS dengan data layanan | **3.308** |
| Jumlah baris | **186.526** |
| Jenis layanan | **316** |

- Setiap jenis layanan menjadi satu kolom biner `layan_<nama>`: 1 = tersedia, 0 = tidak. Nama kolom dipotong 50 karakter.
- `total_layanan` = jumlah baris layanan setiap RS, yaitu jumlah jenis layanan yang tersedia.
- Seluruh 316 kolom `layan_` masuk domain layanan. Sebagian di antaranya juga masuk domain fasilitas penunjang (14 kolom) dan penunjang operasional (4 kolom); lihat [domain dan angka](domain_dan_angka.md).

---

## 15 layanan terbanyak

| Layanan | Jumlah RS |
|---|---|
| Pelayanan Gawat Darurat Umum 24 jam & 7 hari seminggu | 3.271 |
| Pelayanan medik dasar / umum | 3.214 |
| Rekam medis dan informasi kesehatan | 3.206 |
| Pelayanan farmasi | 3.187 |
| Pengelolaan limbah / kesehatan lingkungan | 3.110 |
| Pemeliharaan Sarana, Prasarana dan fasilitas | 3.105 |
| Kesehatan anak | 3.087 |
| Sistem informasi dan komunikasi / SIRS / IT | 3.077 |
| Penyakit dalam | 3.058 |
| Anestesi | 3.048 |
| Obstetri dan ginekologi | 3.022 |
| Sterilisasi / CSSD | 2.977 |
| Bedah | 2.952 |
| Radiologi | 2.914 |
| Pelayanan KIA/KB | 2.879 |
