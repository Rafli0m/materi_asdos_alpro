# ==============================================================================
# PRAKTIKUM ALGORITMA DAN PEMROGRAMAN - PERTEMUAN 6
# Soal 71: Pendaftaran Tiga Anggota Kelompok
# ==============================================================================

"""
CERITA SOAL:
Dosen meminta ketua kelompok untuk memasukkan 3 nama anggota kelompoknya
satu per satu melalui terminal untuk disimpan ke dalam sebuah list.
"""

# 1. Buat list kosong anggota_kelompok = []
anggota_kelompok = []

# 2. Gunakan perulangan for urutan in range(0, 3): untuk meminta input nama anggota
#    dan menambahkannya ke anggota_kelompok menggunakan .append()
for urutan in range(0, 3):
    nama_anggota = input(f"Masukkan nama anggota ke-{urutan + 1}: ")
    anggota_kelompok.append(nama_anggota)

# 3. Setelah perulangan berakhir, tampilkan seluruh isi anggota_kelompok
print(anggota_kelompok)
