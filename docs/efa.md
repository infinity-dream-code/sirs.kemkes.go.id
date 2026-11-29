# Jalur A: Exploratory Factor Analysis (EFA)

[← Kembali ke README](../README.md)

EFA meringkas banyak variabel menjadi sedikit **faktor laten** (faktor tersembunyi) dengan melihat variabel mana yang naik-turun bersama. Pada penelitian ini, EFA dijalankan terpisah di setiap domain, lalu skor faktor kelima domain digabung menjadi 35 kolom yang menjadi masukan K-Means.

Notebook: [`Skripsi/01_efa.ipynb`](../Skripsi/01_efa.ipynb) (±8 detik). Data: tarikan SIRS 12–13 Oktober 2026, 3.310 RS.

---

## Langkah di setiap domain

1. Fitur domain yang simpangan bakunya nol dikeluarkan, lalu matriks korelasi Pearson dihitung.
2. **Uji kelayakan** dengan *Kaiser-Meyer-Olkin* (KMO) dan uji Bartlett (pustaka `factor_analyzer`).
   - KMO ≥ 0,6 dipakai sebagai acuan praktis, dan Bartlett p < 0,05 berarti matriks korelasi layak difaktorkan.
   - Domain dengan KMO < 0,6 tetap dianalisis seperti penelitian sebelumnya, ditafsirkan hati-hati, dan dicatat sebagai keterbatasan.
3. **Jumlah faktor ditetapkan** sama dengan penelitian sebelumnya, yaitu 10/10/10/3/2.
   - Di kode: `max(2, min(jumlah eigenvalue > 1, 10))`, artinya kriteria Kaiser dibatasi paling sedikit 2 dan paling banyak 10 faktor per domain.
   - Jumlah faktor menurut Kaiser tanpa batas tetap dihitung sebagai pembanding.
4. **Ekstraksi dengan *Principal Axis Factoring* (PAF)**, ditulis sendiri dengan NumPy.
   - Alasannya: `factor_analyzer` dengan `method='principal'` sebenarnya menghitung komponen utama (SVD tanpa komunalitas), bukan PAF.
   - Komunalitas awal berupa *squared multiple correlation* (SMC), dibatasi pada rentang 0,005–0,995.
   - Diagonal matriks korelasi diganti komunalitas, lalu *eigenvector* dengan *eigenvalue* terbesar dikalikan akar *eigenvalue*-nya untuk memperoleh *loading*.
   - Komunalitas diperbarui dari jumlah kuadrat *loading*, dan proses diulang sampai perubahan maksimumnya < 0,000001 atau mencapai 1.000 iterasi.
   - Batas atas 0,995 mencegah komunalitas mencapai 1 (kasus Heywood).
5. **Rotasi Varimax** (`factor_analyzer`). Faktor diurutkan menurut variansi yang dijelaskan, dan tandanya diseragamkan sehingga jumlah *loading* tiap faktor tidak negatif.
6. **Skor faktor dengan metode regresi:** F = Z R⁻¹ Λ.
   - Z = data domain yang distandardisasi, R⁻¹ = kebalikan matriks korelasi domain, dan Λ = matriks *loading* terotasi.
   - Hasilnya diperiksa: tidak ada nilai kosong dan tidak ada skor dengan nilai mutlak 100 atau lebih.
   - EFA bersifat deterministik, sehingga cukup dijalankan sekali.

Alasan memakai Varimax:
- mengikuti penelitian sebelumnya (Jondya et al., 2026b);
- rotasi ortogonal yang paling banyak dipakai peneliti;
- karena ortogonal, *loading* sama dengan korelasi faktor–variabel, sehingga sebanding dengan korelasi Pearson laten–fitur pada *autoencoder* untuk ukuran keterlacakan.

---

## Hasil per domain

| Domain | Fitur | KMO | Bartlett | Kaiser tanpa batas | Faktor dipakai | Variansi kumulatif |
|---|---|---|---|---|---|---|
| SDM | 122 | 0,906 | p < 0,001 | 32 | 10 | 39,45% |
| Layanan | 316 | 0,981 | p < 0,001 | 51 | 10 | 43,65% |
| Kapasitas tempat tidur | 32 | 0,807 | p < 0,001 | 10 | 10 | 43,23% |
| Fasilitas penunjang | 14 | 0,836 | p < 0,001 | 3 | 3 | 50,36% |
| Penunjang operasional | 4 | 0,554 | p < 0,001 | 2 | 2 | 30,41% |
| **Jumlah** | **488 (470 unik)** | | | | **35** | |

Catatan:
- Pada domain SDM dan layanan, angka 10 adalah batas atas di kode, bukan hasil kriteria Kaiser murni.
- Tidak ada komunalitas yang menyentuh batas 0,995.
- KMO penunjang operasional 0,554 tergolong *miserable*, dan domain ini hanya punya 4 variabel untuk 2 faktor (idealnya paling sedikit 3 variabel per faktor). Faktor di domain ini ditafsirkan hati-hati.

Contoh *loading* (domain fasilitas penunjang, 14 kolom → 3 faktor; nama faktor masih usulan):
- **F1:** radiologi abdomen 0,902, toraks 0,876, anak 0,827, muskuloskeletal 0,698, intervensi 0,520.
- **F2:** radiologi traktus urinarius-genitalia 0,945, traktus digestivus 0,927, neuroradiologi 0,468.
- **F3:** CT scan 0,703, bank darah 0,605, laboratorium mikrobiologi 0,482, radiologi gigi 0,400.
- Komunalitas radiologi abdomen 0,847, sedangkan laboratorium gizi hanya 0,048 (hampir seluruh variansinya unik).

---

## Keluaran

| Berkas | Isi |
|---|---|
| `data/tarikan_2026-10-12/hasil/skripsi_faktor_efa.csv` | 3.310 × 42: 7 kolom identitas + 35 skor faktor |
| `output/tarikan_2026-10-12/skripsi_efa_loading.csv` | *Loading* terotasi dan komunalitas setiap fitur |
| `output/tarikan_2026-10-12/skripsi_efa_varians.csv` | Variansi yang dijelaskan setiap faktor |
| `output/tarikan_2026-10-12/skripsi_efa_fitur.csv` | Daftar fitur per domain |
| `output/tarikan_2026-10-12/skripsi_efa_fitur_teratas.csv` | Fitur dengan *loading* terbesar per faktor |
| `output/tarikan_2026-10-12/skripsi_efa_perbandingan_paper.csv` | Fitur, KMO, dan jumlah faktor dibandingkan dengan nilai pada penelitian sebelumnya |
| `output/tarikan_2026-10-12/skripsi_efa_scree.png` | *Scree plot* per domain |

Nama kolom faktor:

| Domain | Kolom |
|---|---|
| SDM | `faktor_sdm_1` sampai `faktor_sdm_10` |
| Layanan | `faktor_layanan_1` sampai `faktor_layanan_10` |
| Kapasitas tempat tidur | `faktor_kapasitas_tt_1` sampai `faktor_kapasitas_tt_10` |
| Fasilitas penunjang | `faktor_fasilitas_penunjang_1` sampai `faktor_fasilitas_penunjang_3` |
| Penunjang operasional | `faktor_penunjang_operasional_1` sampai `faktor_penunjang_operasional_2` |

Penjelasan EFA dengan bahasa sederhana ada di [materi sempro](materi_sempro.md#efa-versi-sederhana).
