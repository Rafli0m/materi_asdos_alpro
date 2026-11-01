# ==============================================================================
# PRAKTIKUM ALGORITMA DAN PEMROGRAMAN - PERTEMUAN 6
# Soal 69: Menjumlahkan Harga Belanjaan di List
# ==============================================================================

"""
CERITA SOAL:
Dinda mencatat harga tiga barang yang dibelinya di minimarket ke dalam sebuah list.
Ia ingin menghitung total uang yang harus dibayarkan menggunakan perulangan for.
"""

# 1. Buat list daftar_harga = [12000, 15000, 8000]
daftar_harga = [12000, 15000, 8000]

# 2. Inisialisasi variabel total_harga = 0
total_harga = 0

# 3. Gunakan perulangan for harga in daftar_harga: untuk menambahkan setiap harga ke dalam total_harga
for harga in daftar_harga:
    total_harga = total_harga + harga

# 4. Tampilkan nilai total_harga setelah perulangan selesai
print(f"Total Harga Belanjaan: Rp{total_harga}")
