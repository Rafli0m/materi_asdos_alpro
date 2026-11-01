# ==============================================================================
# PRAKTIKUM ALGORITMA DAN PEMROGRAMAN - PERTEMUAN 6
# Soal 76: Pembaruan Koleksi Buku Perpustakaan Mini
# ==============================================================================

"""
CERITA SOAL:
Pengelola taman bacaan baru saja menerima sumbangan satu buku baru dan harus
menarik satu buku lama yang rusak dari daftar koleksi, kemudian menampilkan daftar buku
terkini.
"""

# 1. Buat list koleksi_buku = ["komik", "novel", "kamus"]
koleksi_buku = ["komik", "novel", "kamus"]

# 2. Tambahkan "ensiklopedia" ke dalam list menggunakan .append()
koleksi_buku.append("ensiklopedia")

# 3. Hapus "novel" dari dalam list menggunakan .remove()
koleksi_buku.remove("novel")

# 4. Gunakan perulangan for buku in koleksi_buku: untuk menampilkan setiap buku yang tersedia
for buku in koleksi_buku:
    print(buku)
