def cetak_menu():
    # Tampilkan pilihan menu yang bisa dipilih pengguna.
    print("\n1. Tampilkan data nilai mahasiswa")
    print("2. Tambahkan data nilai mahasiswa")
    print("3. Hitung rata-rata nilai")
    print("4. Keluar")

def tampilkan_data():
    # Mode "r" digunakan untuk membaca isi file data_mahasiswa.txt.
    with open("data_mahasiswa.txt", "r") as file:
        # readlines() membaca seluruh baris di dalam file ke dalam list.
        list_mahasiswa = file.readlines()

        if list_mahasiswa == []:
            print("\nData masih kosong.")
            return

        nomor = 1
        # Telusuri setiap baris pada list_mahasiswa.
        for baris in list_mahasiswa:
            # strip() menghapus karakter baris baru (\n), lalu split(",") memisahkan nama dan nilai.
            data = baris.strip().split(",")
            nama = data[0]
            nilai = int(data[1])

            if nilai >= 70:
                status = "Lulus"
            else:
                status = "Tidak Lulus"

            print(f"{nomor}. {nama} | Nilai: {nilai} | Status: {status}")
            nomor += 1

def tambahkan_data(nama, nilai):
    # Mode "a" menambahkan data ke akhir file tanpa menghapus isi sebelumnya.
    with open("data_mahasiswa.txt", "a") as file:
        # Karakter \n memastikan data berikutnya ditulis pada baris baru.
        file.write(f"{nama},{nilai}\n")

def hitung_rata_rata():
    # Mode "r" digunakan untuk membaca seluruh baris dari file.
    with open("data_mahasiswa.txt", "r") as file:
        list_mahasiswa = file.readlines()

        if list_mahasiswa == []:
            print("\nData masih kosong.")
            return

        total_nilai = 0
        jumlah_mahasiswa = 0
        # Jumlahkan seluruh nilai mahasiswa satu per satu.
        for baris in list_mahasiswa:
            data = baris.strip().split(",")
            total_nilai += int(data[1])
            jumlah_mahasiswa += 1

        rata_rata = total_nilai / jumlah_mahasiswa
        print(f"\nJumlah mahasiswa : {jumlah_mahasiswa}")
        print(f"Rata-rata nilai  : {rata_rata:.2f}")

# Perulangan menu terus berjalan sampai pengguna memilih untuk keluar.
while True:
    cetak_menu()
    menu = input("Masukan menu [1-4] : ")

    # Menu 1: membaca dan menampilkan seluruh data nilai mahasiswa dari file.
    if menu == "1":
        tampilkan_data()

    # Menu 2: meminta nama dan nilai baru lalu menyimpannya ke file.
    elif menu == "2":
        nama_baru = input("Masukan nama baru : ")
        nilai_baru = int(input("Masukan nilai     : "))
        tambahkan_data(nama_baru, nilai_baru)
        print("Data berhasil ditambahkan.")

    # Menu 3: membaca seluruh nilai dari file lalu menghitung rata-ratanya.
    elif menu == "3":
        hitung_rata_rata()

    # Menu 4: menghentikan perulangan dengan break untuk keluar dari program.
    elif menu == "4":
        break

    # Tangani masukan selain pilihan menu yang tersedia.
    else:
        print("\nPilihan tidak valid")
