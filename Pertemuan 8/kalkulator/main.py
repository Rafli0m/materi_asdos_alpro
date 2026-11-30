from rumus import penjumlahan,pengurangan,perkalian,pembagian
from pesan import menu, salah_input, penutup

while True:
    menu()
    pilihan = int(input("Silahkan Pilih Menu 1-5: "))

    if pilihan == 1:
        angka1 = float(input("Masukkan angka Pertama: "))
        angka2 = float(input("Masukkan angka Kedua: "))
        hasil = penjumlahan(angka1, angka2)
        print(f"Hasil: {angka1} + {angka2} = {hasil}")
    elif pilihan == 2:
        angka1 = float(input("Masukkan angka Pertama: "))
        angka2 = float(input("Masukkan angka Kedua: "))
        hasil = pengurangan(angka1, angka2)
        print(f"Hasil: {angka1} - {angka2} = {hasil}")
    elif pilihan == 3:
        angka1 = float(input("Masukkan angka Pertama: "))
        angka2 = float(input("Masukkan angka Kedua: "))
        hasil = perkalian(angka1, angka2)
        print(f"Hasil: {angka1} * {angka2} = {hasil}")
    elif pilihan == 4:
        angka1 = float(input("Masukkan angka Pertama: "))
        angka2 = float(input("Masukkan angka Kedua: "))
        hasil = pembagian(angka1, angka2)
        print(f"Hasil: {angka1} / {angka2} = {hasil}")
    elif pilihan == 5:
        penutup()
        break
    else:
        salah_input()