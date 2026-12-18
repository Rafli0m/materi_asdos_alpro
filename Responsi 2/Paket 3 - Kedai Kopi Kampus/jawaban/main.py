import random
import kopi

NAMA_FILE = "pesanan.txt"


def muat_data():
    """Membaca data awal dari pesanan.txt ke dalam list."""
    daftar_pesanan = []
    try:
        with open(NAMA_FILE, "r") as file:
            for baris in file:
                baris = baris.strip()
                if baris != "":
                    bagian = baris.split("|")
                    data = {
                        "kode": bagian[0],
                        "nama": bagian[1],
                        "menu": bagian[2],
                        "jumlah": int(bagian[3]),
                        "total": int(bagian[4]),
                    }
                    daftar_pesanan.append(data)
    except FileNotFoundError:
        pass
    return daftar_pesanan


def simpan_data(data):
    """Menambahkan satu data pesanan terbaru ke file pesanan.txt."""
    with open(NAMA_FILE, "a") as file:
        baris = f"{data['kode']}|{data['nama']}|{data['menu']}|{data['jumlah']}|{data['total']}\n"
        file.write(baris)


def tambah_pesanan(daftar_pesanan):
    print("\n--- Tambah Pesanan Kopi ---")

    while True:
        nama = input("Nama pembeli: ").strip()
        if nama == "":
            print("[ERROR] Nama pembeli tidak boleh kosong!")
        else:
            break

    while True:
        menu_input = input("Menu kopi (Americano/Latte): ").strip().capitalize()
        if menu_input not in ["Americano", "Latte"]:
            print("[ERROR] Menu harus Americano atau Latte!")
        else:
            break

    while True:
        try:
            jumlah = int(input("Jumlah beli (cup): "))
            if jumlah <= 0:
                print("[ERROR] Jumlah beli minimal 1 cup!")
            else:
                break
        except ValueError:
            print("[ERROR] Jumlah beli harus berupa angka bulat!")

    subtotal, diskon, total = kopi.hitung_biaya(menu_input, jumlah)
    kode = f"KPI-{random.randint(100, 999)}"

    data_baru = {
        "kode": kode,
        "nama": nama,
        "menu": menu_input,
        "jumlah": jumlah,
        "total": total,
    }
    daftar_pesanan.append(data_baru)
    simpan_data(data_baru)

    print("\n=== Struk Pesanan Kopi ===")
    print(f"Kode Pesanan : {kode}")
    print(f"Nama Pembeli : {nama}")
    print(f"Menu Kopi    : {menu_input}")
    print(f"Jumlah Beli  : {jumlah} cup")
    print(f"Subtotal     : Rp{subtotal}")
    print(f"Diskon       : Rp{diskon}")
    print(f"Total Bayar  : Rp{total}")


def lihat_daftar(daftar_pesanan):
    if len(daftar_pesanan) == 0:
        kopi.pesan_data_kosong()
        return

    print("\n=== Daftar Pesanan Kedai Kopi ===")
    total_pendapatan = 0
    nomor = 1
    for item in daftar_pesanan:
        print(
            f"{nomor}. [{item['kode']}] {item['nama']} - "
            f"{item['menu']} ({item['jumlah']} cup) - Rp{item['total']}"
        )
        total_pendapatan += item["total"]
        nomor += 1

    print("---------------------------------")
    print(f"Jumlah Pesanan   : {len(daftar_pesanan)}")
    print(f"Total Pendapatan : Rp{total_pendapatan}")


def undi_gratis(daftar_pesanan):
    if len(daftar_pesanan) == 0:
        print("\n[INFO] Belum ada peserta undian.")
        return

    pemenang = random.choice(daftar_pesanan)
    print("\n=== Undian Voucher Gratis 1 Cup Kopi ===")
    print(f"Kode Pesanan  : {pemenang['kode']}")
    print(f"Nama Pemenang : {pemenang['nama']}")
    print("Selamat! Voucher berlaku untuk pembelian berikutnya.")


def main():
    daftar_pesanan = muat_data()

    while True:
        print("\n=== MENU KEDAI KOPI KAMPUS ===")
        print("1. Tambah Pesanan")
        print("2. Lihat Daftar Pesanan")
        print("3. Undi Kopi Gratis")
        print("4. Keluar")

        try:
            pilihan = int(input("Pilih menu (1-4): "))
        except ValueError:
            print("[ERROR] Pilihan menu harus berupa angka!")
            continue

        if pilihan == 1:
            tambah_pesanan(daftar_pesanan)
        elif pilihan == 2:
            lihat_daftar(daftar_pesanan)
        elif pilihan == 3:
            undi_gratis(daftar_pesanan)
        elif pilihan == 4:
            kopi.pesan_keluar()
            break
        else:
            print("[ERROR] Menu tidak tersedia, pilih angka 1 sampai 4!")


if __name__ == "__main__":
    main()
