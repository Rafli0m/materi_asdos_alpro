from Rak import tambah, hapus
from pesan import tampilkan_menu, lihat, penutup, salah

daftar_buku = []

while True:
    tampilkan_menu()
    pilihan = int(input("Pilih Menu 1-5: "))

    if pilihan == 1:
        judul = input("Masukkan Judul Buku: ")
        tambah(daftar_buku,judul)
    elif pilihan == 2:
        judul = input("Masukkan Judul Buku: ")
        hapus(daftar_buku,judul)
    elif pilihan == 3:
        lihat(daftar_buku)
    elif pilihan == 4:
        penutup()
        break
    else:
        salah()