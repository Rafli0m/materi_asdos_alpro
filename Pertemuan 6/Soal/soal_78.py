# ==============================================================================
# PRAKTIKUM ALGORITMA DAN PEMROGRAMAN - PERTEMUAN 6
# Soal 78: Program Manajemen Catatan Belanja
# ==============================================================================

"""
CERITA SOAL:
Ibu rumah tangga membutuhkan program menu berulang sederhana untuk melihat
daftar belanjaan dan menambahkan barang belanjaan baru sebelum pergi ke pasar.
"""

# 1. Buat list awal daftar_belanja = ["beras", "telur"]
daftar_belanja = ["beras", "telur"]

# 2. Gunakan while True untuk menampilkan pilihan menu: "1" Lihat belanjaan, "2" Tambah belanjaan, dan "3" Keluar
while True:
    print("\n===== MENU CATATAN BELANJA =====")
    print("1. Lihat belanjaan")
    print("2. Tambah belanjaan")
    print("3. Keluar")
    
    pilihan = input("Pilih menu (1/2/3): ")
    
    # 3. Jika pilih "1", tampilkan seluruh isi daftar_belanja menggunakan perulangan for
    if pilihan == "1":
        print("--- Daftar Belanjaan ---")
        for barang in daftar_belanja:
            print(barang)
            
    # 4. Jika pilih "2", minta input nama barang dan tambahkan ke list menggunakan .append()
    elif pilihan == "2":
        barang_baru = input("Masukkan nama barang: ")
        daftar_belanja.append(barang_baru)
        print(f"'{barang_baru}' berhasil ditambahkan ke daftar belanjaan.")
        
    # 5. Jika pilih "3", hentikan perulangan menggunakan break
    elif pilihan == "3":
        print("Program selesai. Selamat berbelanja!")
        break
        
    else:
        print("Pilihan tidak valid.")
