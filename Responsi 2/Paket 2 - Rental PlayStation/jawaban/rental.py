# Modul fungsi perhitungan dan pesan untuk Rental PlayStation


def hitung_biaya(konsol, durasi):
    """Menghitung subtotal, diskon, dan total bayar sewa PS."""
    if konsol == "PS4":
        harga_per_jam = 10000
    else:
        harga_per_jam = 15000

    subtotal = harga_per_jam * durasi

    if durasi >= 4:
        diskon = int(subtotal * 0.10)
    else:
        diskon = 0

    total = subtotal - diskon
    return subtotal, diskon, total


def pesan_data_kosong():
    """Menampilkan pesan ketika belum ada data penyewaan."""
    print("\n[INFO] Belum ada data penyewaan yang tercatat.")


def pesan_keluar():
    """Menampilkan pesan penutup saat keluar dari program."""
    print("\nTerima kasih telah menggunakan program Rental PlayStation!")
