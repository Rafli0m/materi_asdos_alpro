# Modul fungsi perhitungan dan pesan untuk Jasa Laundry Kiloan


def hitung_biaya(jenis, berat):
    """Menghitung subtotal, diskon, dan total bayar laundry."""
    if jenis == "Reguler":
        harga_per_kg = 6000
    else:
        harga_per_kg = 10000

    subtotal = harga_per_kg * berat

    if berat >= 5:
        diskon = int(subtotal * 0.10)
    else:
        diskon = 0

    total = subtotal - diskon
    return subtotal, diskon, total


def pesan_data_kosong():
    """Menampilkan pesan ketika belum ada data cucian."""
    print("\n[INFO] Belum ada data cucian yang tercatat.")


def pesan_keluar():
    """Menampilkan pesan penutup saat keluar dari program."""
    print("\nTerima kasih telah menggunakan program Jasa Laundry Kiloan!")
