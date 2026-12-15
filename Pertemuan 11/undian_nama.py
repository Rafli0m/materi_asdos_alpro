"""Program undian dan pengacakan daftar nama menggunakan library bawaan random."""

# Mengimpor library random untuk memilih dan mengacak elemen pada list.
import random

# Daftar nama awal peserta undian.
daftar_nama = ["Budi", "Siti", "Andi", "Dewi", "Rizky"]


def cetak_menu():
    # Tampilkan pilihan menu utama kepada pengguna.
    print("\nProgram Undian & Acak Nama")
    print("1. Tampilkan daftar nama")
    print("2. Tambah nama peserta")
    print("3. Pilih 1 pemenang acak")
    print("4. Pilih beberapa pemenang acak (tanpa duplikat)")
    print("5. Acak urutan nama")
    print("6. Keluar")


def tampilkan_nama():
    # Tampilkan semua nama peserta beserta nomor urutnya.
    print("\nDaftar Peserta:")
    nomor = 1
    for nama in daftar_nama:
        print(f"{nomor}. {nama}")
        nomor = nomor + 1


def tambah_nama():
    # Minta nama peserta baru dan pastikan input tidak kosong.
    nama_baru = input("Masukkan nama peserta baru: ").strip()
    if nama_baru == "":
        print("Nama peserta tidak boleh kosong.")
        return

    daftar_nama.append(nama_baru)
    print(f"{nama_baru} berhasil ditambahkan.")


def pilih_satu_pemenang():
    # random.choice() memilih 1 elemen secara acak dari list.
    pemenang = random.choice(daftar_nama)
    print(f"Pemenang undian: {pemenang}")


def pilih_beberapa_pemenang():
    # Minta jumlah pemenang dan validasi agar berupa bilangan bulat.
    try:
        jumlah = int(input(f"Masukkan jumlah pemenang [1-{len(daftar_nama)}]: "))
    # ValueError muncul jika pengguna memasukkan selain bilangan bulat.
    except ValueError:
        print("Input harus berupa bilangan bulat.")
        return

    # Pastikan jumlah pemenang berada dalam rentang jumlah peserta yang tersedia.
    if jumlah < 1 or jumlah > len(daftar_nama):
        print(f"Masukkan angka antara 1 sampai {len(daftar_nama)}.")
        return

    # random.sample() memilih beberapa elemen acak tanpa ada nama yang sama.
    pemenang_list = random.sample(daftar_nama, jumlah)
    print("\nDaftar Pemenang Undian:")
    nomor = 1
    for nama in pemenang_list:
        print(f"{nomor}. {nama}")
        nomor = nomor + 1


def acak_urutan():
    # random.shuffle() mengacak urutan elemen list secara langsung.
    random.shuffle(daftar_nama)
    print("\nUrutan nama berhasil diacak:")
    tampilkan_nama()


# Perulangan menu terus berjalan sampai pengguna memilih keluar.
while True:
    cetak_menu()
    menu = input("Pilih menu [1-6]: ")

    # Menu 1: menampilkan seluruh daftar peserta.
    if menu == "1":
        tampilkan_nama()

    # Menu 2: menambahkan nama peserta baru ke dalam list.
    elif menu == "2":
        tambah_nama()

    # Menu 3: memilih 1 pemenang acak menggunakan random.choice().
    elif menu == "3":
        pilih_satu_pemenang()

    # Menu 4: memilih beberapa pemenang acak unik menggunakan random.sample().
    elif menu == "4":
        pilih_beberapa_pemenang()

    # Menu 5: mengacak urutan list menggunakan random.shuffle().
    elif menu == "5":
        acak_urutan()

    # Menu 6: menghentikan perulangan untuk keluar dari program.
    elif menu == "6":
        print("Program selesai.")
        break

    # Tangani masukan selain pilihan menu yang tersedia.
    else:
        print("Pilihan tidak valid. Pilih menu 1 sampai 6.")
