# Domain dan Angka Kunci

[← Kembali ke README](../README.md)

Dokumen ini menjelaskan angka-angka yang paling sering tertukar (802, 785, 488, 470, 315, dan 35), definisi lima domain, serta sifat data. Semua angka berasal dari tarikan SIRS 12–13 Oktober 2026 dan sudah dicek ulang terhadap berkas data.

---

## Angka kunci

| Angka | Arti |
|---|---|
| **802** | Jumlah **kolom** `fitur.csv`: 17 kolom profil + 785 fitur numerik. Ini jumlah kolom, bukan jumlah fitur |
| **785** | Seluruh fitur numerik |
| **488** | Jumlah **keanggotaan** fitur pada lima domain (122 + 316 + 32 + 14 + 4) |
| **470** | Fitur **unik** setelah kolom yang masuk lebih dari satu domain dihitung sekali. Inilah masukan EFA dan *autoencoder* |
| **315** | Fitur yang tidak dipakai: 785 − 470 |
| **35** | Jumlah dimensi representasi: 35 faktor EFA (10 + 10 + 10 + 3 + 2) = ukuran *bottleneck autoencoder* |

```
802 kolom
├── 17 kolom profil (nama, kelas, alamat, dan lain-lain) → identitas, bukan masukan
└── 785 fitur numerik
    ├── 470 dipakai       = 122 SDM + 316 layanan + 32 tempat tidur
    └── 315 tidak dipakai = 269 jenis tenaga (sdm_) + 43 kelompok tenaga (grpsdm_) + 3 kolom total (total_)
```

---

## Komposisi 785 fitur numerik

| Kelompok | Awalan | Jumlah | Jenis nilai |
|---|---|---|---|
| Agregat | `total_` | 3 | Cacah (`total_tt`, `total_layanan`, `total_sdm`) |
| Tempat tidur per kelas perawatan | `tt_` | 32 | Cacah |
| Layanan | `layan_` | 316 | Biner (1 = tersedia, 0 = tidak) |
| SDM per jenis tenaga | `sdm_` | 391 | Cacah |
| SDM per kelompok tenaga | `grpsdm_` | 43 | Cacah |
| **Jumlah** | | **785** | |

---

## Lima domain

Definisi domain mengikuti penelitian sebelumnya (Jondya et al., 2026b), sehingga hasilnya dapat dibandingkan.

| Domain | Kriteria pemilihan kolom | Jumlah fitur | Faktor EFA |
|---|---|---|---|
| SDM | Kolom `sdm_` yang namanya memuat dokter, perawat, bidan, administrasi, atau manajemen | 122 | 10 |
| Layanan | Seluruh kolom `layan_` | 316 | 10 |
| Kapasitas tempat tidur | Seluruh kolom `tt_` | 32 | 10 |
| Fasilitas penunjang | Kolom `layan_` yang namanya memuat laborator, radiolog, ct_scan, bank_darah, atau rontgen | 14 | 3 |
| Penunjang operasional | Kolom `layan_` yang namanya memuat cssd, steril, farmasi, laundry, linen, atau gizi | 4 | 2 |
| **Jumlah keanggotaan** | | **488** | **35** |
| **Fitur unik** | | **470** | |

Mengapa 488 menjadi 470:
- Domain fasilitas penunjang dan penunjang operasional adalah himpunan bagian dari domain layanan.
- Ada 17 kolom yang masuk lebih dari satu domain: 16 kolom masuk dua domain, dan `layan_laboratorium_gizi` masuk tiga domain.
- Kelebihan hitungnya 16 + 2 = 18, sehingga 488 − 18 = 470.
- Analogi: anak yang ikut dua ekskul tercatat dua kali di daftar ekskul, padahal orangnya satu.

---

## Fitur yang tidak dipakai (315)

- 269 kolom `sdm_` yang namanya tidak memuat kata kunci domain SDM, 43 kolom `grpsdm_`, dan 3 kolom `total_`.
- 269 kolom jenis tenaga itu memuat **53,6% seluruh tenaga** (650.972 dari 1.214.642 orang).
  - Di dalamnya termasuk `sdm_ners` (122.732 orang) dan `sdm_apoteker` (22.620 orang).
  - Kolom "perawat (non ners)" masuk domain karena namanya memuat kata "perawat", sedangkan kolom "ners" tidak.
- Tenaga tersebut tetap terbaca melalui `total_sdm` pada profil segmen. Hal ini dicatat sebagai keterbatasan penelitian.

---

## Sifat data

- 81,2% sel pada 470 fitur bernilai nol, dan 255 dari 470 fitur bernilai nol pada lebih dari 90% RS. Pada seluruh 785 fitur, 82,6% sel bernilai nol.
- Sebarannya sangat menceng. Contohnya, median total SDM adalah 256 tenaga, sedangkan nilai tertingginya 8.537 tenaga.
- Data berupa campuran nilai biner (layanan) dan cacah (tenaga dan tempat tidur).
- Pada 470 fitur tidak ada kolom konstan maupun kolom kembar (kolom yang nilainya identik di seluruh RS), sehingga semuanya dipertahankan.
- Fitur yang sangat jarang terisi tetap dipertahankan agar definisi domain sama dengan penelitian sebelumnya dan layanan atau tenaga yang langka tetap terwakili.

---

## Catatan data mentah

- **19 label di luar skema 802 kolom** tidak dibuat menjadi kolom sendiri, tetapi tetap dihitung di kolom `total_*`. Daftarnya ada di `data/tarikan_2026-10-12/olahan/label_tak_dikenal.csv`.
  - 18 jenis SDM baru, misalnya Psikolog Klinis (671 RS, 1.142 tenaga). Totalnya 0,10% seluruh tenaga.
  - 1 kelas tempat tidur "ujicoba B" (9 TT, data uji coba).
- **29 dari 3.310 RS** di data bersih tidak punya baris di paling sedikit satu tabel (tempat tidur, layanan, atau SDM), sehingga fitur tabel itu bernilai nol. Uji sensitivitas tanpa ke-29 RS ini belum dijalankan.
- **12 RS** dibuang karena semua fiturnya bernilai nol; ke-12 RS ini tidak punya baris di ketiga tabel. Daftarnya ada di `data/tarikan_2026-10-12/olahan/rs_dibuang_semua_fitur_nol.csv`.
