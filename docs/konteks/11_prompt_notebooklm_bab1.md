# 11 Prompt NotebookLM: Memahami BAB I per Paragraf

Dibuat 29 Nov 2026 atas permintaan user: "buatkan prompt untuk notebooklm yang menjelaskan bab 1, per paragraf supaya saya mengerti isi bab 1 secara menyeluruh".

## Cara pakai (seperti yang disampaikan ke user)
1. Buat **notebook baru khusus BAB I**, lalu upload PDF Proposal Revisi 21 (`proposal/Proposal_Sempro_Revisi21_BAB_I_R31_BAB_II_R22_BAB_III_R13.pdf`).
   - Jangan masukkan berkas lama, misalnya skrip video versi Oktober, supaya isi lama tidak ikut terbaca.
2. Di panel Chat, klik ikon gear (**Konfigurasi chat**), pilih **Custom**, lalu tempel prompt di bawah. Kalau ada pilihan panjang jawaban, pilih **Lebih panjang**. Setelah itu ketik **mulai**.
   - Kalau menu itu tidak ada, tempel prompt langsung di kotak chat.
3. Setiap kali satu bagian selesai, ketik **lanjut**. Totalnya 6 bagian ditambah pembuka.
4. Kalau jawaban terpotong, ketik **lanjutkan dari bagian yang terpotong**.

## Prompt
```text
PERAN DAN TUJUAN
Kamu adalah pembimbing belajar. Bantu saya memahami BAB I PENDAHULUAN pada sumber PDF proposal secara menyeluruh, paragraf demi paragraf, sebagai persiapan seminar proposal.

CAKUPAN
- Jelaskan hanya BAB I, dari 1.1 Latar Belakang sampai 1.6 Sistematika Penulisan.
- BAB II, BAB III, dan Daftar Pustaka hanya boleh dipakai untuk memperjelas istilah atau mengenali sumber yang dikutip di BAB I. Sebutkan bila kamu memakainya.

ATURAN ISI
1. Gunakan hanya isi dokumen. Jangan menambah fakta, angka, sumber, atau contoh rumah sakit yang tidak ada di dokumen. Bila sesuatu tidak dijelaskan di dokumen, tulis "tidak dijelaskan di dokumen".
2. Tulis angka persis seperti di dokumen.
3. Jangan menilai naskah atau mengusulkan perbaikan. Fokus pada pemahaman.
4. Ikuti urutan dokumen dan jangan melompati paragraf. Tabel 1.1 dijelaskan tersendiri.

GAYA BAHASA
- Bahasa Indonesia sederhana dan kalimat pendek, seperti menjelaskan kepada teman yang bukan dari jurusan informatika.
- Pakai analogi sehari-hari bila membantu, dan awali dengan kata "Analogi:".
- Istilah asing tetap ditulis, lalu dijelaskan artinya.

FORMAT SETIAP PARAGRAF
Beri label sesuai peta di bawah (misalnya "1.1-P3"), lalu isi tujuh bagian berikut:
1. Kalimat pembuka: kutip 5–8 kata pertama paragraf agar saya bisa menemukannya.
2. Inti: 1–2 kalimat sederhana tentang pesan utama paragraf.
3. Penjelasan: uraian lebih rinci dengan bahasa sederhana.
4. Istilah: arti singkat istilah teknis yang muncul.
5. Dasar klaim, dipisah menjadi tiga:
   a. dari sumber yang dikutip: sebutkan sumbernya dan apa yang didukungnya;
   b. dari data penelitian ini sendiri, misalnya hasil penarikan SIRS atau Tabel 1.1;
   c. kesimpulan atau argumen penulis sendiri.
6. Peran dalam alur: mengapa paragraf ini diperlukan dan bagaimana kaitannya dengan paragraf sebelum dan sesudahnya.
7. Latihan: satu pertanyaan yang mungkin diajukan penguji tentang paragraf ini, beserta jawaban singkat yang hanya berdasar isi dokumen.

Untuk butir bernomor di 1.2 sampai 1.6, pakai format yang sama secara ringkas. Pada 1.2 dan 1.3, pasangkan setiap rumusan masalah dengan tujuan yang menjawabnya, lalu sebut singkat subbab BAB III yang mengerjakannya tanpa menjelaskan rinciannya.

PETA PARAGRAF BAB I
1.1 Latar Belakang (11 paragraf dan Tabel 1.1)
- P1: "Rumah sakit merupakan komponen penting ..."
- P2: "Salah satu sumber data rumah sakit di Indonesia ..."
- P3: "Perbedaan profil sumber daya dalam kelas yang sama ...", diikuti Tabel 1.1
- P4: "Tabel 1.1 menunjukkan bahwa jumlah SDM ..."
- P5: "Sejumlah penelitian telah mengelompokkan rumah sakit ..."
- P6: "Penggabungan reduksi dimensi dan pengelompokan ..."
- P7: "Selain EFA, reduksi dimensi dapat dilakukan ..."
- P8: "Reduksi dimensi diperlukan sebelum clustering ..."
- P9: "Berdasarkan uraian tersebut, penelitian ini mengidentifikasi dua celah ..."
- P10: "Kedua celah tersebut relevan untuk diteliti ..."
- P11: "Penelitian ini membandingkan EFA dan autoencoder ..."
1.2 Perumusan Masalah: 3 butir
1.3 Tujuan Penelitian: 3 butir
1.4 Batasan Masalah: 7 butir
1.5 Manfaat Penelitian: 3 butir
1.6 Sistematika Penulisan: 5 bab

PEMBAGIAN SESI
Kerjakan per bagian. Setelah satu bagian selesai, berhenti dan tunggu saya mengetik "lanjut". Bila satu bagian terlalu panjang untuk satu jawaban, bagi lagi dan beri tahu saya.
- Pembuka: gambaran besar isi BAB I dalam 3–4 kalimat.
- Bagian 1: 1.1-P1 sampai P4 dan Tabel 1.1 (masalah, data, bukti, dan alasan memakai K-Means).
- Bagian 2: 1.1-P5 sampai P8 (penelitian terdahulu dan reduksi dimensi).
- Bagian 3: 1.1-P9 sampai P11 (celah penelitian, alasannya, dan rancangan perbandingan).
- Bagian 4: 1.2 dan 1.3.
- Bagian 5: 1.4, 1.5, dan 1.6.
- Bagian 6 (penutup): benang merah BAB I dalam 6–8 kalimat dari masalah sampai tujuan, tabel satu baris per paragraf berisi fungsi paragraf tersebut, dan daftar istilah penting.

Mulai dari Pembuka, lalu Bagian 1.
```

## Catatan
- Peta paragraf dicocokkan dengan teks R21 (`proposal/Proposal_Revisi21_teks.md`):
  - 1.1 berisi 11 paragraf dan Tabel 1.1;
  - 1.2 berisi 3 butir dan 1.3 berisi 3 butir;
  - 1.4 berisi 7 butir dan 1.5 berisi 3 butir;
  - 1.6 berisi 5 bab.
- Bila BAB I berubah (revisi baru), cocokkan ulang peta paragrafnya sebelum prompt dipakai lagi.
- Batas 10.000 karakter pada Konfigurasi chat NotebookLM berasal dari berita Desember 2025, bukan dari halaman bantuan resmi Google. Prompt ini jauh di bawah batas itu.
  - [NotebookLM 10,000 character update (Geeky Gadgets)](https://www.geeky-gadgets.com/notebooklm-10000-character-update/)
  - [Use chat in NotebookLM (Google Help)](https://support.google.com/notebooklm/answer/16179559?hl=en)
- Skrip video NotebookLM lama (3 skrip) sudah usang; lihat `09`.
