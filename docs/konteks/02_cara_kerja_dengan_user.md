# 02 Cara Kerja dengan User

## Komunikasi
- Bahasa Indonesia sederhana. Jawab pertanyaan utama di kalimat pertama, lalu tambahkan penjelasan seperlunya.
- Beri **satu** jawaban pasti. Jangan beri dua versi "yang benar" yang saling bertentangan.
  - Kalau jawaban sendiri ternyata salah, akui langsung dan tegas. User menghargai koreksi seperti itu.
- Pakai analogi sehari-hari. Analogi yang terbukti berhasil:
  - **ekskul:** anak yang ikut dua ekskul dihitung dua kali, untuk menjelaskan 488 vs 470;
  - **rapor siswa:** nilai pelajaran = variabel, kemampuan tersembunyi = faktor (EFA);
  - **kampung:** rumah dalam satu kampung berdekatan dan antarkampung berjauhan, untuk metrik klaster;
  - **memutar peta:** untuk rotasi Varimax.
- Untuk bahan sempro atau bimbingan:
  - sediakan kalimat siap ucap dalam bahasa lisan;
  - uji: apakah bisa dibaca dan diucapkan dalam 30 detik?
- User kadang meminta gaya super ringkas ("caveman"). Kalau diminta, potong basa-basi, tetapi istilah teknis tetap utuh.
- Peka terhadap klaim kelengkapan ("seluruh RS", "data terbaru"). Selalu sertakan bukti atau tanggal.
- User sering mengirim cuplikan teks sumber berbahasa Inggris untuk memastikan klaim. Cocokkan ke PDF dan sebut nomor halamannya.

## Pertanyaan ≠ perintah
- Kalau user bertanya ("kenapa", "apa", "di mana", "sudah benar kah"), **jawab saja dan jangan ubah file.**
- Kalau menemukan kesalahan di file yang sudah dikirim, laporkan dan tawarkan perbaikan. Jangan langsung diedit.
- Kalau diberi tugas, kerjakan itu saja dan **jangan menumpangkan usulan lain.**
  - Contoh 12 Nov: saat diminta memperbaiki 2.2.8, saya ikut mengusulkan menghapus kalimat PCA. User menjawab: "perbaiki saja yang saya suruh".
- Temuan di luar tugas cukup dicatat sekali, jangan diulang-ulang.
- "Kalau yang sudah benar biarkan saja."
- Pengecualian: user jelas meminta perubahan ("buat perbaikannya", "tambahkan", "cek dan perbaiki"). Untuk "cek dan perbaiki", sebutkan dulu apa yang akan diubah.

## Alur revisi yang terbukti berhasil
1. User bertanya atau ragu. Jawab dulu dengan bukti dari sumber atau data.
2. Usulkan kalimat atau perubahan persisnya, lalu tanyakan.
3. Setelah user menjawab "ya/oke/perbaiki/kerjakan", buat berkas BARU:
   - **folder `Revisi N+1` sendiri**, berisi docx bersih;
   - `_Stabilo` (sorotan per sumber) bila diminta;
   - `Catatan_Perubahan_..._RevisiN_ke_RevisiN+1` untuk perubahan besar;
   - PDF.
4. Verifikasi:
   - teks identik kecuali bagian yang diubah;
   - sitasi cocok dengan Daftar Pustaka;
   - XML valid;
   - nomor halaman di Daftar Isi/Gambar/Tabel masih cocok.
5. Laporkan dengan bahasa sederhana: apa yang berubah, di halaman berapa, dan path lengkap berkasnya.

Aturan berkas:
- **Jangan menimpa atau menghapus versi lama.** User menolak penghapusan versi lama, jadi jangan tawarkan berulang.
- Hapus hanya bila user jelas meminta. Sebut nama berkas persisnya, konfirmasi, dan hapus lewat Recycle Bin.
  - Pernah terjadi salah hapus: permintaan "yang tidak dipakai" ternyata dimaksudkan untuk berkas lain.
- Kalau gabungan proposal perlu dibuat ulang, mulai dari docx R21 (format terbaru), jangan dari file bab di `Perbaikan`.
- Kalau ada `~$nama.docx` di folder, berkas sedang dibuka di Word. Simpan dengan nama versi baru.
- Lokasi simpan:
  - Selama ini revisi disimpan di `C:\Skripsi\Skripsi\...` (proposal di `Proposal_Sempro\Revisi N\`).
  - Pada revisi pertama di akun baru, konfirmasi ke user apakah hasil baru disimpan di folder ini atau di folder lama.

## Penyebutan dosen
- Bu Linna = dospem 1, Bu Aisha = dospem 2. Tulis "arahan Bu Aisha" atau "arahan Bu Linna", **jangan** "arahan dosen pembimbing".
- Kalau asal arahan tidak jelas, cari di riwayat lalu konfirmasi ke user sebelum menulis nama.
- Teks yang ditujukan ke dosen (balasan komentar, catatan perubahan) **tanpa kata "saya"**.

## Integritas isi (mengikuti skill ARS yang dipakai user)
- Setiap tahap selesai, berhenti dan minta konfirmasi sebelum lanjut.
- Sebelum review atau finalisasi, cek integritas:
  - referensi ada dan cocok dengan Daftar Pustaka;
  - angka cocok dengan keluaran notebook;
  - klaim didukung sumbernya.
- Setiap sumber diverifikasi lewat DOI atau pencarian web. Tidak ada referensi, angka, atau hasil yang dikarang.
  - Bila belum bisa dicek, tulis "tidak dapat diverifikasi".
- Keputusan isi tetap di tangan user: judul, rumusan, kontribusi, dan pilihan metode.
- Kalimat yang masih bias atau tidak pasti **jangan dimasukkan** ke naskah (instruksi tegas user).

## Keputusan user yang tidak boleh diusulkan ulang
- Kalimat PCA di BAB II 2.2.4 (AE linear setara PCA) **tetap**.
- 2.2.8 tidak diringkas. User memilih R22 dan menolak R23 versi ringkas.
- Proposal tanpa Halaman Judul dan tanpa Lampiran.
- PPT tanpa slide pembatas BAB I/II/III dan tanpa slide Daftar Pustaka.
- PPT: urutan poin Latar Belakang slide 2 sengaja berbeda dari urutan paragraf naskah.
- Daftar Isi memuat sub-subbab x.x.x, padahal pedoman 3.1.8 melarangnya. Ini pilihan user.
- BAB III **tidak** menampilkan hasil (KMO, Silhouette, dan sebagainya) maupun ukuran lapisan tersembunyi *autoencoder*. Keduanya masuk BAB IV.
  - Untuk BAB III, user mengikuti arahan Bu Aisha.
  - Subbab 3.9.2–3.9.5 dihapus tanpa Lampiran 2.
- PCA tidak lagi dipakai sebagai pembanding di BAB III. Uji kewajaran hanya arsitektur dasar vs 4 varian.
- Kata "celah" tidak dipakai di pembuka 2.1. Arahan Bu Aisha: katakan penelitian ini **melanjutkan** penelitian sebelumnya.
- Gambar naskah hanya hitam + merah (#C00000), masing-masing dengan baris "Sumber: diadaptasi dari …".

## Kebiasaan teknis yang disukai user
- Laporan akhir menyebut path lengkap berkas.
- Format PDF disertakan untuk setiap docx atau pptx final.
- Kalau ada efek samping (misalnya halaman bergeser), laporkan meski tidak diminta memperbaiki.
