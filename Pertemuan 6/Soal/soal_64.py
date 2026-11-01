# ==============================================================================
# PRAKTIKUM ALGORITMA DAN PEMROGRAMAN - PERTEMUAN 6
# Soal 64: Menambah Peserta Kursus Baru
# ==============================================================================

"""
CERITA SOAL:
Lembaga kursus bahasa memiliki daftar peserta awal. Ketika ada satu pendaftar baru
yang datang ke meja administrasi, petugas langsung menambahkan namanya ke dalam daftar.
"""

# 1. Buat list daftar_peserta = ["andi", "budi", "citra"]
daftar_peserta = ["andi", "budi", "citra"]

# 2. Minta input nama peserta baru dari pengguna ke dalam variabel peserta_baru
peserta_baru = input("Masukkan nama peserta baru: ")

# 3. Tambahkan peserta_baru ke dalam daftar_peserta menggunakan .append()
daftar_peserta.append(peserta_baru)

# 4. Tampilkan isi daftar_peserta terbaru ke layar
print(daftar_peserta)
