# ==============================================================================
# PRAKTIKUM ALGORITMA DAN PEMROGRAMAN - PERTEMUAN 6
# Soal 77: Cetak Tabel Perkalian dengan range()
# ==============================================================================

"""
CERITA SOAL:
Seorang siswa ingin membuat program yang mencetak hasil perkalian suatu angka
mulai dari pengali 1 sampai 5 secara berurutan.
"""

# 1. Minta input sebuah bilangan bulat ke dalam variabel angka
angka = int(input("Masukkan sebuah bilangan bulat: "))

# 2. Gunakan perulangan for pengali in range(1, 6):
for pengali in range(1, 6):
    # 3. Di dalam perulangan, hitung hasil = angka * pengali dan tampilkan dengan f-string "{angka} x {pengali} = {hasil}"
    hasil = angka * pengali
    print(f"{angka} x {pengali} = {hasil}")
