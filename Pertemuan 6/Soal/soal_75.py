# ==============================================================================
# PRAKTIKUM ALGORITMA DAN PEMROGRAMAN - PERTEMUAN 6
# Soal 75: Fungsi Hitung Total Donasi dari List
# ==============================================================================

"""
CERITA SOAL:
Bendahara kegiatan amal membutuhkan fungsi yang menerima daftar nominal donasi
dalam bentuk list dan mengembalikan hasil penjumlahan seluruh donasi tersebut.
"""

# 1. Buat fungsi hitung_total_donasi(list_donasi) yang menerima parameter berupa list angka
def hitung_total_donasi(list_donasi):
    # 2. Di dalam fungsi, gunakan variabel total = 0 dan perulangan for nominal in list_donasi:
    #    untuk menjumlahkan seluruh donasi
    total = 0
    for nominal in list_donasi:
        total = total + nominal
    
    # 3. Kembalikan (return) nilai total
    return total

# Tampilkan hasilnya saat fungsi dipanggil dengan list [20000, 50000, 30000]
hasil_donasi = hitung_total_donasi([20000, 50000, 30000])
print(f"Total Donasi: Rp{hasil_donasi}")
