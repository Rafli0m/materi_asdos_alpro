# ==============================================================================
# PRAKTIKUM ALGORITMA DAN PEMROGRAMAN - PERTEMUAN 9
# TAHAP 6: Gabungan Fungsi, List, Menu while True, & Error Handling
# ==============================================================================

"""
PENJELASAN UNTUK MAHASISWA:
Pada tahap terakhir ini, kita menggabungkan semua materi dari pertemuan sebelumnya:
- Fungsi (`def` dengan parameter dan `return`)
- Struktur data `list`
- Menu berulang (`while True`)
- Handling error (`try - except - else`, `ValueError`, `ZeroDivisionError`,
  `IndexError`, `raise`, dan `KeyboardInterrupt`).
"""


def tampilkan_menu():
    """Menampilkan pilihan menu utama kasir kantin."""
    print("\n===== MENU KASIR KANTIN AMAN =====")
    print("1. Tambah harga barang")
    print("2. Lihat daftar harga & rata-rata")
    print("3. Hapus harga berdasarkan nomor")
    print("4. Keluar")


def tampilkan_daftar_harga(daftar_harga):
    """Mencetak seluruh harga barang beserta nomor urutnya."""
    for nomor, harga in enumerate(daftar_harga, start=1):
        print(f"{nomor}. Rp{harga}")


def hitung_rata_rata(daftar_harga):
    """Menghitung rata-rata harga; memicu ZeroDivisionError jika list kosong."""
    total = sum(daftar_harga)
    jumlah_item = len(daftar_harga)
    return total / jumlah_item


def validasi_harga(harga):
    """Memastikan harga bernilai positif; jika tidak, lempar ValueError."""
    if harga <= 0:
        raise ValueError("Harga barang harus lebih dari Rp0.")
    return harga


daftar_harga = []

while True:
    try:
        tampilkan_menu()
        menu = input("Pilih menu [1-4]: ")

        if menu == "1":
            input_harga = int(input("Masukkan harga barang (Rp): "))
            harga_valid = validasi_harga(input_harga)
            daftar_harga.append(harga_valid)
            print(f"Berhasil menambahkan barang seharga Rp{harga_valid}.")

        elif menu == "2":
            print("\n--- Daftar Harga Barang ---")
            tampilkan_daftar_harga(daftar_harga)

            # Jika list masih kosong, len(daftar_harga) == 0 -> memicu ZeroDivisionError
            rata_rata = hitung_rata_rata(daftar_harga)
            print(f"Total item : {len(daftar_harga)}")
            print(f"Rata-rata  : Rp{rata_rata:.2f}")

        elif menu == "3":
            if len(daftar_harga) == 0:
                print("Daftar masih kosong, tidak ada yang bisa dihapus.")
                continue

            tampilkan_daftar_harga(daftar_harga)

            nomor_hapus = int(input("Masukkan nomor barang yang dihapus: "))
            if nomor_hapus <= 0:
                raise ValueError("Nomor barang minimal 1.")

            harga_terhapus = daftar_harga.pop(nomor_hapus - 1)
            print(f"Barang seharga Rp{harga_terhapus} berhasil dihapus.")

        elif menu == "4":
            print("Terima kasih! Program kasir ditutup.")
            break

        else:
            print("Menu tidak tersedia. Silakan pilih angka 1 sampai 4.")

    except ValueError as e:
        print(f"Kesalahan Input: {e}")

    except ZeroDivisionError:
        print("Belum ada data harga barang sehingga rata-rata belum bisa dihitung.")

    except IndexError:
        print(f"Nomor barang tidak ditemukan! Pilih antara 1 sampai {len(daftar_harga)}.")

    except KeyboardInterrupt:
        print("\nProgram dihentikan paksa oleh pengguna.")
        break
