# Data SDM / Tenaga

[← Kembali ke README](../README.md)

Jumlah tenaga per jenis dan per grup untuk setiap RS, tarikan 12–13 Oktober 2026 (`data/tarikan_2026-10-12/mentah/data_sdm.csv`, tidak dipublikasikan bersama data mentah lainnya).

---

## Struktur kolom

| Kolom | Isi |
|---|---|
| `kode_rs` | Kode RS |
| `grup_sdm` | Grup atau kategori tenaga |
| `jenis_sdm` | Jenis tenaga (spesifik) |
| `jumlah_sdm` | Jumlah tenaga |

---

## Statistik

| Keterangan | Nilai |
|---|---|
| RS dengan data SDM | **3.289** |
| Jumlah baris | **171.247** |
| Jenis SDM | **409** (391 menjadi kolom `sdm_`; 18 jenis baru hanya masuk `total_sdm`) |
| Grup SDM | **43** (kolom `grpsdm_`) |
| Jumlah seluruh tenaga | **1.215.868** |

Cara kolom dibentuk:
- Setiap jenis tenaga menjadi kolom `sdm_<nama>` dan setiap grup menjadi kolom `grpsdm_<nama>`, berisi jumlah tenaga. Nama jenis dipotong 50 karakter dan nama grup 40 karakter.
- 18 jenis tenaga baru tidak ada di skema 802 kolom, misalnya Psikolog Klinis (671 RS, 1.142 tenaga). Jenis ini tidak menjadi kolom sendiri, tetapi tetap dihitung di `total_sdm`. Totalnya 1.226 tenaga (0,10%). Daftarnya ada di `data/tarikan_2026-10-12/olahan/label_tak_dikenal.csv`.
- `total_sdm` = seluruh tenaga (klinis dan non-klinis) yang tercatat di RS.

Catatan data:
- **10.175 baris (167.194 tenaga, 13,8%) tidak memiliki grup.** Sebagian besar berupa "Tenaga Umum Lainnya yang belum tercantum" (134.489), Keamanan (17.600), Juru Mudi (8.807), dan Pengarsipan (3.550).
  - Tenaga ini tetap masuk kolom `sdm_` dan `total_sdm`, tetapi tidak masuk kolom `grpsdm_` mana pun.
  - Akibatnya, jumlah seluruh kolom `grpsdm_` (1.048.674) lebih kecil daripada jumlah `total_sdm` (1.215.868).
  - Kolom `grpsdm_` tidak termasuk 470 fitur analisis, sehingga hal ini tidak memengaruhi hasil.
- **Domain SDM hanya memakai 122 dari 391 kolom `sdm_`**, yaitu kolom yang namanya memuat dokter, perawat, bidan, administrasi, atau manajemen. Sebanyak 269 kolom lainnya memuat 53,6% seluruh tenaga, termasuk ners dan apoteker. Rinciannya ada di [domain dan angka](domain_dan_angka.md).

---

## Grup tenaga klinis dan non-klinis

| Kategori | Jumlah grup |
|---|---|
| Tenaga klinis (bidang kesehatan) | 39 |
| Tenaga non-klinis (manajemen, TI, dan lain-lain) | 4 |

---

## Tenaga klinis: dokter dan subspesialis

| Nama Kolom | Profesi |
|------------|---------|
| `grpsdm_pelayanan_medik_umum` | Dokter umum |
| `grpsdm_pelayanan_medik_spesialis_dasar` | Dokter spesialis dasar |
| `grpsdm_pelayanan_medik_spesialis_lain` | Dokter spesialis lain |
| `grpsdm_pelayanan_medik_spesialis_gigi` | Dokter gigi spesialis |
| `grpsdm_subspesialis_anestesi_dan_terapi_intensi` | Subspesialis anestesi |
| `grpsdm_subspesialis_bedah_anak_dan_atau_dokter_` | Subspesialis bedah anak |
| `grpsdm_subspesialis_bedah_plastik` | Subspesialis bedah plastik |
| `grpsdm_subspesialis_bedah_saraf_dan_atau_dokter` | Subspesialis bedah saraf |
| `grpsdm_subspesialis_jantung_dan_pembuluh_darah_` | Subspesialis jantung |
| `grpsdm_subspesialis_kedokteran_fisik_dan_rehabi` | Subspesialis fisik & rehabilitasi |
| `grpsdm_subspesialis_kedokteran_nuklir` | Subspesialis nuklir |
| `grpsdm_subspesialis_kedokteran_jiwa_dan_atau_do` | Subspesialis jiwa |
| `grpsdm_subspesialis_kulit_dan_kelamin_dan_atau_` | Subspesialis kulit & kelamin |
| `grpsdm_subspesialis_mata_dan_atau_dokter_spesia` | Subspesialis mata |
| `grpsdm_subspesialis_orthopaedi_dan_traumatologi` | Subspesialis orthopaedi |
| `grpsdm_subspesialis_paru_dan_atau_dokter_spesia` | Subspesialis paru |
| `grpsdm_subspesialis_patologi_klinik_dan_atau_do` | Subspesialis patologi klinik |
| `grpsdm_subspesialis_radiologi_dan_atau_dokter_s` | Subspesialis radiologi |
| `grpsdm_subspesialis_saraf_dan_atau_dokter_spesi` | Subspesialis saraf |
| `grpsdm_subspesialis_telinga_hidung_tenggorok_da` | Subspesialis THT-KL |
| `grpsdm_subspesialis_urologi` | Subspesialis urologi |
| `grpsdm_subspesialis_anak_dan_atau_dokter_spesia` | Subspesialis anak |
| `grpsdm_subspesialis_bedah_dan_atau_dokter_spesi` | Subspesialis bedah |
| `grpsdm_subspesialis_obstetri_dan_ginekologi_dan` | Subspesialis obsgin |
| `grpsdm_subspesialis_penyakit_dalam_dan_atau_dok` | Subspesialis penyakit dalam |
| `grpsdm_subspesialis_gizi_klinik` | Subspesialis gizi klinik |
| `grpsdm_subspesialis_dan_atau_dokter_spesialis_d` | Subspesialis lainnya |

---

## Tenaga klinis: non-dokter

| Nama Kolom | Profesi |
|------------|---------|
| `grpsdm_tenaga_keperawatan_dan_kebidanan` | Perawat & bidan |
| `grpsdm_tenaga_kefarmasian___apoteker` | Apoteker |
| `grpsdm_tenaga_kefarmasian___ttk` | Asisten apoteker |
| `grpsdm_tenaga_gizi` | Ahli gizi |
| `grpsdm_tenaga_keteknisian_medis` | Lab, radiografer, dll |
| `grpsdm_tenaga_keterapian_fisik` | Fisioterapis, dll |
| `grpsdm_tenaga_psikologi_klinis` | Psikolog klinis |
| `grpsdm_tenaga_kesehatan_lingkungan` | Kesehatan lingkungan |
| `grpsdm_tenaga_kesehatan_masyarakat` | Kesehatan masyarakat |
| `grpsdm_tenaga_kesehatan_tradisional` | Kesehatan tradisional |
| `grpsdm_tenaga_teknik_biomedika` | Elektromedis, dll |
| `grpsdm_asisten_tenaga_kesehatan` | Asisten nakes |

---

## Tenaga non-klinis

| Nama Kolom | Profesi |
|------------|---------|
| `grpsdm_tenaga_penunjang___dukungan_manajemen` | Manajemen |
| `grpsdm_tenaga_penunjang___dukungan_ti` | IT |
| `grpsdm_tenaga_penunjang___struktural` | Struktural |
| `grpsdm_tenaga_penunjang___lainnya` | Lainnya |

---

## 10 grup SDM terbanyak

Diurutkan menurut jumlah tenaga. Baris tanpa grup (167.194 tenaga) tidak dihitung.

| Grup | Jumlah tenaga |
|---|---|
| Tenaga keperawatan dan kebidanan | 487.360 |
| Tenaga Penunjang - Dukungan Manajemen | 111.836 |
| Pelayanan Medik Umum | 82.218 |
| Tenaga Teknik Biomedika | 60.845 |
| Pelayanan Medik Spesialis Lain | 58.584 |
| Tenaga Kefarmasian - TTK | 40.738 |
| Tenaga Keteknisian Medis | 37.134 |
| Pelayanan Medik Spesialis Dasar | 35.837 |
| Tenaga Kefarmasian - Apoteker | 22.620 |
| Asisten Tenaga Kesehatan | 16.520 |
