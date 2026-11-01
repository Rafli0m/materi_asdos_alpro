# ==============================================================================
# PRAKTIKUM ALGORITMA DAN PEMROGRAMAN - PERTEMUAN 6
# Soal 67: Cetak Daftar Barang Gudang
# ==============================================================================

"""
CERITA SOAL:
Petugas gudang ingin menampilkan setiap nama barang yang tersimpan di dalam
daftar inventaris satu per satu ke layar agar mudah diperiksa.
"""

# 1. Buat list list_barang = ["radio", "kertas", "kursi"]
list_barang = ["radio", "kertas", "kursi"]

# 2. Gunakan perulangan for barang in list_barang: untuk membaca setiap elemen
for barang in list_barang:
    # 3. Tampilkan setiap elemen dengan format f-string "Barang: {barang}"
    print(f"Barang: {barang}")
