# ==============================================================================
# PRAKTIKUM ALGORITMA DAN PEMROGRAMAN - PERTEMUAN 9
# SOAL 2: PENCARIAN BUKU PERPUSTAKAAN BERDASARKAN NOMOR URUT
# ==============================================================================


daftar_buku = ["Algoritma Dasar", "Belajar Python", "Struktur Data"]

while True:
    print("\n===== MENU PERPUSTAKAAN =====")
    print("1. Cari Buku")
    print("2. Keluar")

    pilihan = input("Pilih menu (1/2): ")

    if pilihan == "1":
        print("\n--- Daftar Buku ---")
        for i in range(len(daftar_buku)):
            print(f"{i + 1}. {daftar_buku[i]}")

        try:
            nomor_cari = int(input("\nMasukkan nomor urut buku: "))

            if nomor_cari < 1:
                print("Nomor urut tidak boleh kurang dari 1.")
            else:
                judul_ketemu = daftar_buku[nomor_cari - 1]
                print(f"Buku ditemukan: {judul_ketemu}")

        except ValueError:
            print("Input tidak valid! Nomor urut harus berupa bilangan bulat.")

        except IndexError:
            print(f"Buku tidak ditemukan! Nomor urut maksimal adalah {len(daftar_buku)}.")

        finally:
            print("Pencarian buku selesai.")

    elif pilihan == "2":
        print("Terima kasih, program selesai.")
        break

    else:
        print("Menu tidak valid. Silakan pilih 1 atau 2.")
