# ==============================================================================
# PRAKTIKUM ALGORITMA DAN PEMROGRAMAN - PERTEMUAN 9
# SOAL 1: KALKULATOR PEMBAGIAN DUA ANGKA
# ==============================================================================

while True:
    print("\n===== MENU KALKULATOR PEMBAGIAN =====")
    print("1. Hitung Pembagian")
    print("2. Keluar")

    pilihan = input("Pilih menu (1/2): ")

    if pilihan == "1":
        try:
            pembilang = float(input("Masukkan angka pembilang : "))
            penyebut = float(input("Masukkan angka penyebut  : "))
            hasil = pembilang / penyebut
            print(f"Hasil: {pembilang} / {penyebut} = {hasil:.2f}")
        except ValueError:
            print("Input tidak valid! Harap masukkan angka.")
        except ZeroDivisionError:
            print("Error: Angka penyebut tidak boleh 0!")

    elif pilihan == "2":
        print("Terima kasih, program selesai.")
        break

    else:
        print("Menu tidak valid. Silakan pilih 1 atau 2.")
