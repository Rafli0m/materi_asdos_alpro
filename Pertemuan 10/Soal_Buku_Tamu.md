# Soal Praktikum — Buku Tamu (`tamu.txt`)

## Deskripsi Soal
Buatlah program Python untuk mencatat dan menampilkan daftar pengunjung (buku tamu) sebuah acara menggunakan file teks. Data nama pengunjung disimpan di dalam file `tamu.txt` dengan ketentuan satu nama pengunjung per baris.

## Ketentuan Program
1. Tampilkan menu untuk menampilkan daftar pengunjung, menambahkan pengunjung baru, atau keluar dari program.
2. Program dapat digunakan berulang kali sampai pengguna memilih keluar.
3. Buat fungsi `cetak_menu()` untuk menampilkan pilihan menu.
4. Buat fungsi `tampilkan_tamu()` untuk membaca seluruh nama pengunjung dari file `tamu.txt` dengan mode `"r"`, lalu menampilkannya satu nama per baris.
5. Buat fungsi `tambahkan_tamu(nama)` untuk menambahkan nama pengunjung baru ke akhir file `tamu.txt` dengan mode `"a"` (setiap nama ditulis pada baris baru).
6. Saat pengguna memilih menu tambah pengunjung, minta input nama pengunjung baru lalu panggil fungsi `tambahkan_tamu(nama)`.
7. Jika pilihan menu tidak tersedia, tampilkan pesan bahwa pilihan tidak valid.