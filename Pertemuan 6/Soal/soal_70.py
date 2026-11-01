# ==============================================================================
# PRAKTIKUM ALGORITMA DAN PEMROGRAMAN - PERTEMUAN 6
# Soal 70: Pembaruan dan Cetak Daftar Tamu
# ==============================================================================

"""
CERITA SOAL:
Sekretariat himpunan mahasiswa memiliki daftar tiga tamu undangan. Tamu kedua
mengonfirmasi pergantian perwakilan, lalu sekretaris perlu mencetak ulang daftar tamu satu
per satu.
"""

# 1. Buat list daftar_tamu = ["doni", "eka", "fajar"]
daftar_tamu = ["doni", "eka", "fajar"]

# 2. Ganti elemen indeks ke-1 (daftar_tamu[1]) menjadi "gilang"
daftar_tamu[1] = "gilang"

# 3. Gunakan perulangan for tamu in daftar_tamu: untuk menampilkan setiap nama tamu ke layar
for tamu in daftar_tamu:
    print(tamu)
