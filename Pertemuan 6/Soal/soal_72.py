# ==============================================================================
# PRAKTIKUM ALGORITMA DAN PEMROGRAMAN - PERTEMUAN 6
# Soal 72: Penyaringan Nilai Praktikum yang Lulus
# ==============================================================================

"""
CERITA SOAL:
Asisten praktikum memiliki daftar nilai dari 5 mahasiswa. Ia ingin menampilkan
hanya nilai-nilai yang mencapai batas kelulusan minimal 75.
"""

# 1. Buat list daftar_nilai = [80, 65, 90, 70, 85]
daftar_nilai = [80, 65, 90, 70, 85]

# 2. Gunakan perulangan for nilai in daftar_nilai: untuk memeriksa setiap nilai
for nilai in daftar_nilai:
    # 3. Di dalam perulangan, gunakan if nilai >= 75: untuk mencetak nilai yang lulus beserta keterangannya
    if nilai >= 75:
        print(f"Nilai {nilai}: Lulus")
