def cetak_menu():
    # Tampilkan pilihan menu yang bisa dipilih pengguna.
    print("\n1. Tampilkan daftar pengunjung")
    print("2. Tambahkan pengunjung baru")
    print("3. Keluar")

def tampilkan_tamu():
    # Mode "r" digunakan untuk membaca isi file tamu.txt.
    with open("tamu.txt", "r") as file:
        # readlines() membaca seluruh baris di dalam file ke dalam list.
        list_tamu = file.readlines()
        # Setiap baris berisi satu nama; strip() menghapus karakter baris baru.
        for tamu in list_tamu:
            print(tamu.strip())

def tambahkan_tamu(nama):
    # Mode "a" menambahkan data ke akhir file tanpa menghapus isi sebelumnya.
    with open("tamu.txt", "a") as file:
        # Karakter \n memastikan nama berikutnya ditulis pada baris baru.
        file.write(f"{nama}\n")

# Perulangan menu terus berjalan sampai pengguna memilih untuk keluar.
while True:
    cetak_menu()
    menu = input("Masukan menu [1-3] : ")

    # Menu 1: membaca dan menampilkan seluruh nama pengunjung dari file.
    if menu == "1":
        tampilkan_tamu()

    # Menu 2: meminta nama pengunjung baru dari pengguna lalu menyimpannya ke file.
    elif menu == "2":
        nama_baru = input("Masukan nama pengunjung baru : ")
        tambahkan_tamu(nama_baru)

    # Menu 3: menghentikan perulangan dengan break untuk keluar dari program.
    elif menu == "3":
        break

    # Tangani masukan selain pilihan menu yang tersedia.
    else:
        print("\nPilihan tidak valid")
