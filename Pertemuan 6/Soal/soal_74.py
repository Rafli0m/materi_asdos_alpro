# ==============================================================================
# PRAKTIKUM ALGORITMA DAN PEMROGRAMAN - PERTEMUAN 6
# Soal 74: Fungsi Cetak Daftar Hadir Mahasiswa
# ==============================================================================

"""
CERITA SOAL:
Pengajar ingin membungkus proses penampilan daftar nama mahasiswa yang hadir ke
dalam sebuah fungsi agar mudah dipanggil kapan saja.
"""

# 1. Buat list daftar_hadir = ["fahmi", "raja", "shabrina"]
daftar_hadir = ["fahmi", "raja", "shabrina"]

# 2. Buat fungsi biasa cetak_kehadiran() tanpa parameter dan tanpa return
def cetak_kehadiran():
    # 3. Di dalam fungsi, gunakan perulangan for nama in daftar_hadir: untuk mencetak setiap nama mahasiswa
    for nama in daftar_hadir:
        print(nama)

# 4. Panggil fungsi cetak_kehadiran()
cetak_kehadiran()
