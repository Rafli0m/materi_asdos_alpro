# ==============================================================================
# PRAKTIKUM ALGORITMA DAN PEMROGRAMAN - PERTEMUAN 9
# SOAL 3: REKAP DAN RATA-RATA NILAI TUGAS MAHASISWA
# ==============================================================================

daftar_nilai = []

while True:
    print("\n===== MENU NILAI TUGAS =====")
    print("1. Tambah Nilai")
    print("2. Hitung Rata-Rata")
    print("3. Keluar")

    pilihan = input("Pilih menu (1/2/3): ")

    if pilihan == "1":
        try:
            nilai = int(input("Masukkan nilai tugas (0-100): "))

            # Validasi rentang nilai menggunakan percabangan
            if nilai < 0 or nilai > 100:
                print("Nilai harus berada di antara 0 sampai 100.")
            else:
                daftar_nilai.append(nilai)
                print(f"Nilai {nilai} berhasil ditambahkan.")

        except ValueError:
            print("Input tidak valid! Nilai harus berupa bilangan bulat.")

    elif pilihan == "2":
        try:
            rata_rata = sum(daftar_nilai) / len(daftar_nilai)
            print(f"Daftar nilai   : {daftar_nilai}")
            print(f"Rata-rata nilai: {rata_rata:.2f}")

        except ZeroDivisionError:
            print("Belum ada nilai yang dimasukkan sehingga rata-rata belum bisa dihitung.")

        finally:
            print("Pengecekan rata-rata selesai.")

    elif pilihan == "3":
        print("Terima kasih, program selesai.")
        break

    else:
        print("Menu tidak valid. Silakan pilih 1, 2, atau 3.")
