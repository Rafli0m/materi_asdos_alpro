# Modul fungsi perhitungan dan pesan untuk Kedai Kopi Kampus


def hitung_biaya(menu, jumlah):
    """Menghitung subtotal, diskon, dan total bayar pesanan kopi."""
    if menu == "Americano":
        harga_per_cup = 15000
    else:
        harga_per_cup = 20000

    subtotal = harga_per_cup * jumlah

    if jumlah >= 3:
        diskon = int(subtotal * 0.10)
    else:
        diskon = 0

    total = subtotal - diskon
    return subtotal, diskon, total


def pesan_data_kosong():
    """Menampilkan pesan ketika belum ada data pesanan."""
    print("\n[INFO] Belum ada data pesanan yang tercatat.")


def pesan_keluar():
    """Menampilkan pesan penutup saat keluar dari program."""
    print("\nTerima kasih telah berkunjung ke Kedai Kopi Kampus!")
