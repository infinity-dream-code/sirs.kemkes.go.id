# Data Tempat Tidur

[← Kembali ke README](../README.md)

Jumlah tempat tidur (TT) per kelas perawatan untuk setiap RS, tarikan 12–13 Oktober 2026 (`data/tarikan_2026-10-12/mentah/data_tempat_tidur.csv`, tidak dipublikasikan bersama data mentah lainnya).

---

## Struktur kolom

| Kolom | Isi |
|---|---|
| `kode_rs` | Kode RS |
| `kelas_tt` | Kelas perawatan atau jenis tempat tidur |
| `jumlah_tt` | Jumlah tempat tidur |

---

## Statistik

| Keterangan | Nilai |
|---|---|
| RS dengan data TT | **3.299** |
| Jumlah baris | **57.047** |
| Baris dengan jumlah > 0 | **32.014** |
| Jenis TT | **33** (32 menjadi kolom `tt_`; "ujicoba B" hanya masuk `total_tt`) |
| Jumlah seluruh TT | **413.015** |

- Setiap jenis TT menjadi satu kolom `tt_<nama>` berisi jumlah TT. Nama kolom tidak dipotong.
- Jenis "ujicoba B" (9 TT, data uji coba) tidak ada di skema 802 kolom, sehingga tidak menjadi kolom sendiri, tetapi tetap dihitung di `total_tt`.

---

## 15 jenis TT terbanyak

Diurutkan menurut jumlah RS yang memiliki TT tersebut (jumlah > 0).

| Jenis TT | RS (jumlah > 0) | Jumlah TT |
|---|---|---|
| Kelas III | 3.185 | 145.884 |
| Kelas I | 3.085 | 65.191 |
| Kelas II | 3.042 | 61.781 |
| Isolasi | 2.832 | 30.106 |
| ICU Dengan Ventilator | 2.719 | 16.881 |
| VIP | 2.682 | 25.850 |
| Perinatologi | 2.170 | 13.001 |
| NICU Dengan Ventilator | 1.982 | 5.657 |
| HCU | 1.625 | 8.409 |
| ICU Tanpa Ventilator | 1.596 | 5.406 |
| VVIP/ Super VIP | 1.456 | 7.897 |
| NICU Tanpa Ventilator | 1.396 | 5.346 |
| PICU Dengan Ventilator | 1.393 | 2.811 |
| PICU Tanpa Ventilator | 819 | 1.821 |
| VK (TT Observasi di R Bersalin) Non Covid | 469 | 1.674 |

Catatan: banyak baris bernilai nol, sehingga jumlah RS yang **mencantumkan** suatu jenis TT bisa jauh lebih besar daripada RS yang benar-benar **memiliki**-nya. Contohnya:
- Isolasi Tanpa Tekanan Negatif tercantum di 2.467 RS, tetapi hanya 113 RS yang jumlahnya > 0.
- IGD Khusus Covid tercantum di 2.343 RS, tetapi hanya 48 RS yang jumlahnya > 0.
