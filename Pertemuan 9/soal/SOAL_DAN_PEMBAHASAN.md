# SOAL LATIHAN & PEMBAHASAN HANDLING ERROR (PERTEMUAN 9)

Dokumen ini berisi **3 soal latihan sederhana untuk pemula** lengkap dengan ketentuan dan solusi kode Python-nya.

---

## Soal 1: Kalkulator Pembagian Dua Angka
**File Solusi:** [`soal_01.py`](./soal_01.py)

### Deskripsi Soal
Buatlah program Python sederhana untuk menghitung hasil pembagian dua angka secara berulang hingga pengguna memilih keluar.

Ketentuan program:
1. Tampilkan menu untuk menghitung pembagian (`1`) atau keluar dari program (`2`).
2. Program dapat digunakan berulang kali sampai pengguna memilih keluar.
3. Saat pengguna memilih menu hitung pembagian, minta dua angka desimal (`float`): pembilang dan penyebut.
4. Gunakan `try-except` untuk menangani `ValueError` jika input bukan angka, tampilkan pesan yang jelas, dan biarkan program tetap berjalan.
5. Gunakan `except ZeroDivisionError` untuk menangani pembagian dengan angka `0`.
6. Gunakan `else` untuk menampilkan hasil pembagian (`2` angka di belakang koma) hanya jika tidak terjadi error.
7. Jika pilihan menu tidak tersedia, tampilkan pesan bahwa menu tidak valid.

---

## Soal 2: Pencarian Buku Perpustakaan Berdasarkan Nomor Urut
**File Solusi:** [`soal_02.py`](./soal_02.py)

### Deskripsi Soal
Buatlah program Python untuk mencari judul buku perpustakaan berdasarkan nomor urut. Data judul buku disimpan dalam sebuah `list`.

Contoh data awal: `["Algoritma Dasar", "Belajar Python", "Struktur Data"]`. Nomor urut buku dimulai dari `1`, sehingga buku pertama adalah nomor `1` dan buku ketiga adalah nomor `3`.

Ketentuan program:
1. Tampilkan menu untuk mencari buku atau keluar dari program.
2. Program dapat digunakan berulang kali sampai pengguna memilih keluar.
3. Saat pengguna memilih pencarian, tampilkan daftar buku terlebih dahulu, satu judul per baris beserta nomor urutnya.
4. Minta nomor urut dan tampilkan judul buku yang sesuai.
5. Gunakan `try-except` untuk menangani `IndexError` jika nomor urut melebihi jumlah buku. Tampilkan pesan yang jelas dan biarkan program tetap berjalan.
6. Gunakan `finally` untuk selalu menampilkan pesan bahwa pencarian selesai, baik buku ditemukan maupun tidak.
7. Jika pilihan menu tidak tersedia, tampilkan pesan bahwa menu tidak valid.
8. Jika input nomor urut bukan bilangan bulat, tangani `ValueError` dengan pesan yang sesuai.
9. Tolak nomor urut kurang dari `1` dengan percabangan.

---

## Soal 3: Rekap dan Rata-Rata Nilai Tugas Mahasiswa
**File Solusi:** [`soal_03.py`](./soal_03.py)

### Deskripsi Soal
Buatlah program Python sederhana untuk mencatat nilai tugas mahasiswa ke dalam `list` dan menghitung rata-ratanya.

Ketentuan program:
1. Siapkan `list` kosong bernama `daftar_nilai = []`.
2. Tampilkan menu: `(1) Tambah Nilai`, `(2) Hitung Rata-Rata`, dan `(3) Keluar`.
3. Program dapat digunakan berulang kali sampai pengguna memilih keluar.
4. Saat memilih Tambah Nilai:
   - Minta input nilai berupa bilangan bulat (`0` sampai `100`).
   - Tangani `ValueError` jika input bukan bilangan bulat.
   - Tolak nilai kurang dari `0` atau lebih dari `100` menggunakan percabangan.
   - Jika valid, masukkan ke `daftar_nilai`.
5. Saat memilih Hitung Rata-Rata:
   - Hitung rata-rata dengan `sum(daftar_nilai) / len(daftar_nilai)`.
   - Gunakan `try-except` untuk menangani `ZeroDivisionError` jika `daftar_nilai` masih kosong.
   - Gunakan `finally` untuk selalu menampilkan pesan bahwa pengecekan rata-rata telah selesai.
6. Jika pilihan menu tidak tersedia, tampilkan pesan bahwa menu tidak valid.
