# ==============================================================================
# PRAKTIKUM ALGORITMA DAN PEMROGRAMAN - PERTEMUAN 6
# Soal 73: Penambahan dan Perhitungan Total Berat Paket
# ==============================================================================

"""
CERITA SOAL:
Kurir ekspedisi sudah memiliki catatan berat 3 paket di dalam list. Sebelum
berangkat, ada 1 paket tambahan yang masuk, lalu kurir menghitung total muatan seluruh
paketnya.
"""

# 1. Buat list berat_paket = [3, 5, 2]
berat_paket = [3, 5, 2]

# 2. Minta input berat paket baru (int) dari pengguna dan tambahkan ke berat_paket menggunakan .append()
paket_baru = int(input("Masukkan berat paket baru (kg): "))
berat_paket.append(paket_baru)

# 3. Gunakan perulangan for dan variabel akumulator total_berat = 0 untuk menjumlahkan
#    seluruh elemen di berat_paket, lalu cetak hasilnya
total_berat = 0
for berat in berat_paket:
    total_berat = total_berat + berat

print(f"Total berat seluruh paket: {total_berat} kg")
