# ==============================================================================
# PRAKTIKUM ALGORITMA DAN PEMROGRAMAN - PERTEMUAN 6
# Soal 79: Program Manajemen Antrean Servis Motor
# ==============================================================================

"""
CERITA SOAL:
Bengkel motor membutuhkan aplikasi terminal untuk mencatat antrean pelanggan
yang datang servis, melihat antrean saat ini, serta menghapus nama pelanggan yang sudah
selesai dilayani.
"""

# 1. Buat list list_antrean = ["fahmi", "raja"] dan fungsi cetak_menu() untuk menampilkan 4 pilihan menu
list_antrean = ["fahmi", "raja"]

def cetak_menu():
    print("\n===== MENU ANTREAN SERVIS MOTOR =====")
    print("1. Lihat Antrean")
    print("2. Tambah Antrean")
    print("3. Hapus Antrean")
    print("4. Keluar")

# 2. Gunakan while True untuk meminta input menu "1" sampai "4"
while True:
    cetak_menu()
    pilihan = input("Pilih menu (1-4): ")
    
    # 3. Menu "1" menampilkan setiap nama di list_antrean dengan perulangan for
    if pilihan == "1":
        print("--- Daftar Antrean Saat Ini ---")
        for nama in list_antrean:
            print(nama)
            
    # Menu "2" menambah nama dengan .append()
    elif pilihan == "2":
        nama_baru = input("Masukkan nama pelanggan: ")
        list_antrean.append(nama_baru)
        print(f"Pelanggan '{nama_baru}' berhasil ditambahkan ke antrean.")
        
    # Menu "3" menghapus nama dengan .remove()
    elif pilihan == "3":
        nama_hapus = input("Masukkan nama pelanggan yang selesai dilayani: ")
        if nama_hapus in list_antrean:
            list_antrean.remove(nama_hapus)
            print(f"Pelanggan '{nama_hapus}' telah dihapus dari antrean.")
        else:
            print(f"Nama '{nama_hapus}' tidak ditemukan di dalam antrean.")
            
    # Menu "4" keluar dengan break
    elif pilihan == "4":
        print("Terima kasih, program antrean selesai.")
        break
        
    # Selain itu mencetak "Menu tidak valid"
    else:
        print("Menu tidak valid")
