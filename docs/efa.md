# EFA — Exploratory Factor Analysis

[← Kembali ke README](../README.md)

Feature engineering berbasis EFA untuk mereduksi 488 fitur menjadi 35 faktor laten yang merepresentasikan karakteristik rumah sakit di Indonesia.

---

## Tujuan EFA

Mereduksi fitur yang saling berkorelasi menjadi faktor-faktor laten yang lebih ringkas dan mudah diinterpretasikan, sebagai input untuk clustering segmentasi RS.

---

## Hasil EFA per Domain

| Domain | Fitur Awal | Faktor | KMO | Status |
|--------|-----------|--------|-----|--------|
| SDM | 122 | 10 | 0.906 | ✅ Baik |
| Layanan | 316 | 10 | 0.981 | ✅ Baik |
| Kapasitas TT | 32 | 10 | 0.784 | ✅ Cukup |
| Fasilitas Penunjang | 14 | 3 | 0.837 | ✅ Baik |
| Penunjang Operasional | 4 | 2 | 0.555 | ⚠️ Kurang |
| **Total** | **488** | **35** | | |

---

## Detail Per Domain

### 1. Domain SDM
Fitur yang digunakan: dokter umum, dokter spesialis, perawat, bidan, tenaga administrasi

| Keterangan | Nilai |
|------------|-------|
| Fitur awal | 122 |
| Faktor | 10 |
| KMO | 0.906 (Baik) |
| Bartlett | Signifikan (p < 0.05) |

### 2. Domain Layanan
Fitur yang digunakan: semua jenis layanan RS (316 layanan)

| Keterangan | Nilai |
|------------|-------|
| Fitur awal | 316 |
| Faktor | 10 |
| KMO | 0.981 (Baik) |
| Bartlett | nan (perlu dicek) |

### 3. Domain Kapasitas TT
Fitur yang digunakan: jumlah tempat tidur per tipe (32 tipe)

| Keterangan | Nilai |
|------------|-------|
| Fitur awal | 32 |
| Faktor | 10 |
| KMO | 0.784 (Cukup) |
| Bartlett | Signifikan (p < 0.05) |

### 4. Domain Fasilitas Penunjang
Fitur yang digunakan: laboratorium, radiologi, CT Scan, bank darah

| Keterangan | Nilai |
|------------|-------|
| Fitur awal | 14 |
| Faktor | 3 |
| KMO | 0.837 (Baik) |
| Bartlett | Signifikan (p < 0.05) |

### 5. Domain Penunjang Operasional
Fitur yang digunakan: CSSD, farmasi, laundry, instalasi gizi

| Keterangan | Nilai |
|------------|-------|
| Fitur awal | 4 |
| Faktor | 2 |
| KMO | 0.555 (Kurang) |
| Bartlett | Signifikan (p < 0.05) |

---

## Output: data_efa_scores.csv

| Keterangan | Nilai |
|------------|-------|
| Jumlah RS | 3.292 |
| Total kolom | 42 |
| Kolom identitas | 7 (kode_rs, jenis, kelas, dll) |
| Kolom faktor | 35 |

### Nama Kolom Faktor

| Kelompok | Kolom |
|----------|-------|
| SDM | `faktor_sdm_1` s/d `faktor_sdm_10` |
| Layanan | `faktor_layanan_1` s/d `faktor_layanan_10` |
| Kapasitas TT | `faktor_kapasitas_tt_1` s/d `faktor_kapasitas_tt_10` |
| Fasilitas Penunjang | `faktor_fasilitas_penunjang_1` s/d `faktor_fasilitas_penunjang_3` |
| Penunjang Operasional | `faktor_penunjang_operasional_1` s/d `faktor_penunjang_operasional_2` |

---

## Metode

| Parameter | Nilai |
|-----------|-------|
| Library | `factor_analyzer` |
| Rotasi | Varimax |
| Penentuan jumlah faktor | Eigenvalue > 1 (Kaiser Rule) |
| Uji kelayakan | KMO + Bartlett's Test |
