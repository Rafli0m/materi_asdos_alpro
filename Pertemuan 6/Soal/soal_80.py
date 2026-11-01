# ==============================================================================
# PRAKTIKUM ALGORITMA DAN PEMROGRAMAN - PERTEMUAN 6
# Soal 80: Program Manajemen Inventaris Alat Laboratorium
# ==============================================================================

"""
CERITA SOAL:
Kepala laboratorium komputer membutuhkan program manajemen inventaris berbasis
menu untuk melihat daftar alat, menambah alat baru, dan menghapus alat yang dipindahkan.
"""

# 1. Buat list list_alat = ["proyektor", "kabel"] dan fungsi cetak_menu() yang mencetak judul serta menu 1 sampai 4
list_alat = ["proyektor", "kabel"]

def cetak_menu():
    print("\n===== INVENTARIS ALAT LABORATORIUM =====")
    print("1. Lihat Daftar Alat")
    print("2. Tambah Alat Baru")
    print("3. Hapus Alat")
    print("4. Keluar")

# 2. Gunakan perulangan while True untuk memanggil cetak_menu() dan meminta input pilihan pengguna
while True:
    cetak_menu()
    pilihan = input("Pilih menu (1-4): ")
    
    # 3. Jika "1" tampilkan seluruh alat dengan for alat in list_alat:
    if pilihan == "1":
        print("--- Daftar Alat Laboratorium ---")
        for alat in list_alat:
            print(alat)
            
    # Jika "2" minta input alat baru lalu tambahkan dengan .append()
    elif pilihan == "2":
        alat_baru = input("Masukkan nama alat baru: ")
        list_alat.append(alat_baru)
        print(f"Alat '{alat_baru}' berhasil ditambahkan.")
        
    # Jika "3" minta input nama alat lalu hapus dengan .remove()
    elif pilihan == "3":
        alat_hapus = input("Masukkan nama alat yang ingin dihapus: ")
        if alat_hapus in list_alat:
            list_alat.remove(alat_hapus)
            print(f"Alat '{alat_hapus}' berhasil dihapus.")
        else:
            print(f"Alat '{alat_hapus}' tidak ditemukan di dalam inventaris.")
            
    # Jika "4" jalankan break
    elif pilihan == "4":
        print("Terima kasih, program inventaris selesai.")
        break
        
    # Jika input lain tampilkan "Menu tidak valid"
    else:
        print("Menu tidak valid")
