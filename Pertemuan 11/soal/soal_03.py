"""Program kuis penjumlahan acak menggunakan library bawaan random."""

# Mengimpor library random untuk menghasilkan dua bilangan acak.
import random


def cetak_menu():
    # Tampilkan pilihan menu utama kepada pengguna.
    print("\nProgram Kuis Penjumlahan Acak")
    print("1. Jawab soal baru")
    print("2. Keluar")


def cek_jawaban(angka1, angka2, jawaban):
    # Periksa apakah jawaban pengguna sama dengan hasil penjumlahan.
    if jawaban == angka1 + angka2:
        return "Benar"
    else:
        return "Salah"


# Perulangan menu terus berjalan sampai pengguna memilih keluar.
while True:
    cetak_menu()
    menu = input("Pilih menu [1-2]: ")

    # Menu 1: membuat soal penjumlahan acak dan memeriksa jawaban pengguna.
    if menu == "1":
        angka1 = random.randint(1, 20)
        angka2 = random.randint(1, 20)

        print(f"\nBerapakah hasil dari {angka1} + {angka2}?")

        try:
            # Konversi input teks menjadi bilangan bulat.
            jawaban = int(input("Masukkan jawabanmu: "))
        # ValueError muncul jika pengguna memasukkan selain bilangan bulat.
        except ValueError:
            print("Input tidak valid. Masukkan bilangan bulat.")
            continue

        # Cek jawaban pengguna lalu tampilkan hasilnya.
        hasil = cek_jawaban(angka1, angka2, jawaban)
        if hasil == "Benar":
            print("Hasil: Benar! Jawabanmu tepat.")
        else:
            print(f"Hasil: Salah. Jawaban yang benar adalah {angka1 + angka2}.")

    # Menu 2: menghentikan perulangan untuk keluar dari program.
    elif menu == "2":
        print("Program selesai.")
        break

    # Tangani masukan selain pilihan menu yang tersedia.
    else:
        print("Pilihan tidak valid. Pilih menu 1 atau 2.")
