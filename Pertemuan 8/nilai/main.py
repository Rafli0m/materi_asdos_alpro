# ==========================================
# File Utama: main.py
# Program Rekap Nilai Mahasiswa
# ==========================================

import nilai
import pesan

# Input data mahasiswa dari pengguna
nama = input("Masukkan nama mahasiswa: ")
nilai_tugas = float(input("Masukkan nilai tugas: "))
nilai_uts = float(input("Masukkan nilai UTS: "))
nilai_uas = float(input("Masukkan nilai UAS: "))

# Hitung nilai akhir dan tentukan predikat melalui modul nilai
nilai_akhir = nilai.hitung_nilai_akhir(nilai_tugas, nilai_uts, nilai_uas)
predikat = nilai.tentukan_predikat(nilai_akhir)

# Cetak hasil rekap melalui modul pesan
pesan.cetak_hasil(nama, nilai_akhir, predikat)
