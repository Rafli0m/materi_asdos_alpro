list = []
def menu():
    print("="*5,"MENU","="*5)
    print("1.tambah Buku")
    print("2.Hapus Buku")
    print("3.lihat Buku Yang tersedia")
    print("4.keluar")
while True:
    menu()
    pilihan = input("Pilih menu (1/2/3/4): ")

    if pilihan == "1":
        item = input("Masukkan data yang ingin ditambah: ")
        list.append(item)
        print(f"{item} berhasil ditambahkan!")

    elif pilihan == "2":
        item = input("Masukkan data yang ingin dihapus: ")
        if item in list:
            list.remove(item)
            print(f"'{item}' berhasil dihapus!")
        else:
            print(f"Data '{item}' tidak ditemukan di dalam list.")

    elif pilihan == "3":
        print("--- Isi List Saat Ini ---")
        if len(list) == 0:
            print("List masih kosong.")
        else:
            for i in list:
                print(f"{i}")

    elif pilihan == "4":
        print("Terima kasih, program selesai!")
        break

    else:
        print("Pilihan tidak valid, silakan masukkan angka 1-4.")
        