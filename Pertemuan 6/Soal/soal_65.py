# ==============================================================================
# PRAKTIKUM ALGORITMA DAN PEMROGRAMAN - PERTEMUAN 6
# Soal 65: Membatalkan Pesanan Makanan
# ==============================================================================

"""
CERITA SOAL:
Pelanggan memesan tiga jenis makanan di kafe, tetapi kemudian meminta kasir untuk
menghapus salah satu makanan dari daftar pesanan karena berubah pikiran.
"""

# 1. Buat list pesanan = ["kopi", "roti", "kentang"]
pesanan = ["kopi", "roti", "kentang"]

# 2. Minta input nama makanan yang ingin dibatalkan ke dalam variabel batal
batal = input("Masukkan nama makanan yang ingin dibatalkan: ")

# 3. Hapus makanan tersebut dari list pesanan menggunakan .remove()
pesanan.remove(batal)

# 4. Tampilkan daftar pesanan yang tersisa ke layar
print(pesanan)
