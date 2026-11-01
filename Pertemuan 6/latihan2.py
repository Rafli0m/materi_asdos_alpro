barang = []
def menu():
    print("===== MENU =====")
    print("1.Lihat barang")
    print("2.Tambah Barang")
    print("3.Hapus Barang")
    print("4.Keluar")

while True:
    menu()
    pilihan = int(input("Pilih Menu 1-4: "))
    if pilihan == 1:
        if len(barang) == 0:
            print("==Barang Masih kosong==")
        else:
            for i in barang:
                print(i)
    elif pilihan == 2:
        tambah_barang = input("Masukkan Nama Barang: ")
        barang.append(tambah_barang)
        print("Barang Berhasil di tambahkan")
    elif pilihan == 3:
        hapus_barang = input("Masukkan Nama Barang: ")
        if hapus_barang in barang:
            barang.remove(hapus_barang)
            print("Barang Berhasil di hapus")
        else:
            print("Barang tidak tersedia")
    elif pilihan == 4:
        print("TERIMAKASIH TELAH MENGGUNAKAN PROGRAM INI")
        break
    else:
        print("pilihan yang anda inputkan tidak tersedia")
