"""Program permainan tebak angka menggunakan library bawaan random."""

# Mengimpor library random untuk menentukan angka rahasia secara acak.
import random


def cetak_menu():
    # Tampilkan pilihan menu utama kepada pengguna.
    print("\nProgram Tebak Angka")
    print("1. Mulai bermain")
    print("2. Keluar")


def mulai_permainan():
    # Menghasilkan satu angka rahasia acak antara 1 sampai 100.
    angka_rahasia = random.randint(1, 100)
    jumlah_percobaan = 0

    print("\nSaya sudah memilih angka antara 1 sampai 100. Coba tebak!")

    # Perulangan terus berjalan sampai tebakan pengguna benar.
    while True:
        try:
            # Konversi input teks menjadi bilangan bulat agar bisa dibandingkan.
            tebakan = int(input("Masukkan tebakanmu [1-100]: "))
        # ValueError muncul jika pengguna memasukkan selain bilangan bulat.
        except ValueError:
            print("Input harus berupa bilangan bulat.")
            continue

        # Pastikan angka tebakan berada dalam rentang 1 sampai 100.
        if tebakan < 1 or tebakan > 100:
            print("Masukkan angka antara 1 sampai 100.")
            continue

        # Tambah penghitung percobaan hanya untuk tebakan yang valid.
        jumlah_percobaan = jumlah_percobaan + 1

        # Bandingkan tebakan pengguna dengan angka rahasia dan beri petunjuk.
        if tebakan < angka_rahasia:
            print("Terlalu kecil! Coba angka yang lebih besar.")
        elif tebakan > angka_rahasia:
            print("Terlalu besar! Coba angka yang lebih kecil.")
        else:
            print(
                f"Selamat! Tebakanmu benar ({angka_rahasia}) "
                f"dalam {jumlah_percobaan} percobaan."
            )
            break


# Perulangan menu terus berjalan sampai pengguna memilih keluar.
while True:
    cetak_menu()
    menu = input("Pilih menu [1-2]: ")

    # Menu 1: memulai satu sesi permainan tebak angka baru.
    if menu == "1":
        mulai_permainan()

    # Menu 2: menghentikan perulangan untuk keluar dari program.
    elif menu == "2":
        print("Program selesai.")
        break

    # Tangani masukan selain pilihan menu yang tersedia.
    else:
        print("Pilihan tidak valid. Pilih menu 1 atau 2.")
