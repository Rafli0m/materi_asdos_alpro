"""Program tebak lempar koin menggunakan library bawaan random."""

# Mengimpor library random untuk menentukan hasil lemparan koin secara acak.
import random

# Daftar sisi koin yang tersedia.
sisi_koin = ["gambar", "angka"]


def cetak_menu():
    # Tampilkan pilihan menu utama kepada pengguna.
    print("\nProgram Tebak Lempar Koin")
    print("1. Mulai bermain")
    print("2. Keluar")


def cek_hasil(tebakan, hasil_koin):
    # Bandingkan tebakan pemain dengan hasil lemparan koin.
    if tebakan == hasil_koin:
        return "Benar"
    else:
        return "Salah"


# Perulangan menu terus berjalan sampai pengguna memilih keluar.
while True:
    cetak_menu()
    menu = input("Pilih menu [1-2]: ")

    # Menu 1: menjalankan satu ronde permainan tebak lempar koin.
    if menu == "1":
        tebakan = input("Masukkan tebakanmu [gambar/angka]: ").strip().lower()

        # Pastikan input tebakan termasuk dalam list sisi_koin.
        if tebakan not in sisi_koin:
            print("Pilihan tidak valid. Masukkan gambar atau angka.")
            continue

        # Ambil satu sisi koin secara acak menggunakan random.choice().
        hasil_koin = random.choice(sisi_koin)

        # Cek hasil tebakan lalu tampilkan rinciannya.
        hasil = cek_hasil(tebakan, hasil_koin)
        print(f"Tebakan pemain : {tebakan}")
        print(f"Hasil koin     : {hasil_koin}")
        print(f"Hasil akhir    : {hasil}")

    # Menu 2: menghentikan perulangan untuk keluar dari program.
    elif menu == "2":
        print("Program selesai.")
        break

    # Tangani masukan selain pilihan menu yang tersedia.
    else:
        print("Pilihan tidak valid. Pilih menu 1 atau 2.")
