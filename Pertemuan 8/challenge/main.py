# ==========================================
# File Utama: main.py
# Program Perhitungan Indeks Massa Tubuh (BMI)
# ==========================================

import bmi
import pesan

# 1. Meminta input dari pengguna
nama = input("Masukkan nama               : ")
berat = float(input("Masukkan berat badan (kg)   : "))
tinggi_cm = float(input("Masukkan tinggi badan (cm)  : "))

# 2. Menghitung nilai BMI dan menentukan kategori melalui modul bmi
nilai_bmi = bmi.hitung_bmi(berat, tinggi_cm)
kategori = bmi.tentukan_kategori(nilai_bmi)

# 3. Menampilkan hasil rekap melalui modul pesan
pesan.cetak_hasil(nama, nilai_bmi, kategori)
