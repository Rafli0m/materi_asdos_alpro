# ==========================================
# Modul: pesan.py
# Berisi fungsi tampilan menu dan pesan
# ==========================================

def tampilkan_menu():
    print("\n" + "=" * 5, "MENU BUKU", "=" * 5)
    print("1. Tambah Buku")
    print("2. Hapus Buku")
    print("3. Lihat Buku Yang Tersedia")
    print("4. Keluar")


def lihat(buku):
    if len(buku) == 0:
        print("Rak Buku Masi kosong")
    else:
        for i in buku:
            print(f"- {i}")

def penutup():
    print("\nTerima kasih, program selesai!")


def salah():
    print("[Peringatan] Pilihan tidak valid, silakan masukkan angka 1-4.")
