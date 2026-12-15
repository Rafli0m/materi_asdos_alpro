"""Program undian doorprize sederhana menggunakan library bawaan random."""

# Mengimpor library random untuk memilih satu pemenang secara acak.
import random

# Daftar nama awal peserta doorprize.
daftar_peserta = ["Budi", "Siti", "Andi", "Dewi", "Rizky"]


def cetak_menu():
    # Tampilkan pilihan menu utama kepada pengguna.
    print("\nProgram Undian Doorprize")
    print("1. Tampilkan daftar peserta")
    print("2. Tambah peserta baru")
    print("3. Undi pemenang")
    print("4. Keluar")


def tampilkan_peserta(daftar_peserta):
    # Tampilkan seluruh nama peserta beserta nomor urutnya.
    print("\nDaftar Peserta:")
    nomor = 1
    for nama in daftar_peserta:
        print(f"{nomor}. {nama}")
        nomor = nomor + 1


def undi_pemenang(daftar_peserta):
    # Pilih satu nama peserta secara acak menggunakan random.choice().
    pemenang = random.choice(daftar_peserta)
    return pemenang


# Perulangan menu terus berjalan sampai pengguna memilih keluar.
while True:
    cetak_menu()
    menu = input("Pilih menu [1-4]: ")

    # Menu 1: menampilkan seluruh daftar peserta.
    if menu == "1":
        tampilkan_peserta(daftar_peserta)

    # Menu 2: menambahkan nama peserta baru ke dalam list.
    elif menu == "2":
        nama_baru = input("Masukkan nama peserta baru: ").strip()

        # Pastikan nama peserta yang dimasukkan tidak kosong.
        if nama_baru == "":
            print("Nama tidak boleh kosong.")
            continue

        daftar_peserta.append(nama_baru)
        print(f"{nama_baru} berhasil ditambahkan.")

    # Menu 3: memanggil fungsi undi_pemenang() dan menampilkan pemenangnya.
    elif menu == "3":
        pemenang = undi_pemenang(daftar_peserta)
        print(f"Pemenang doorprize: {pemenang}")

    # Menu 4: menghentikan perulangan untuk keluar dari program.
    elif menu == "4":
        print("Program selesai.")
        break

    # Tangani masukan selain pilihan menu yang tersedia.
    else:
        print("Pilihan tidak valid. Pilih menu 1 sampai 4.")
