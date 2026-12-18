import random
import laundry

NAMA_FILE = "cucian.txt"


def muat_data():
    """Membaca data awal dari cucian.txt ke dalam list."""
    daftar_cucian = []
    try:
        with open(NAMA_FILE, "r") as file:
            for baris in file:
                baris = baris.strip()
                if baris != "":
                    bagian = baris.split("|")
                    data = {
                        "kode": bagian[0],
                        "nama": bagian[1],
                        "jenis": bagian[2],
                        "berat": int(bagian[3]),
                        "total": int(bagian[4]),
                    }
                    daftar_cucian.append(data)
    except FileNotFoundError:
        pass
    return daftar_cucian


def simpan_data(data):
    """Menambahkan satu data cucian terbaru ke file cucian.txt."""
    with open(NAMA_FILE, "a") as file:
        baris = f"{data['kode']}|{data['nama']}|{data['jenis']}|{data['berat']}|{data['total']}\n"
        file.write(baris)


def tambah_cucian(daftar_cucian):
    print("\n--- Tambah Data Cucian ---")

    while True:
        nama = input("Nama pelanggan: ").strip()
        if nama == "":
            print("[ERROR] Nama pelanggan tidak boleh kosong!")
        else:
            break

    while True:
        jenis_input = input("Jenis layanan (Reguler/Express): ").strip().capitalize()
        if jenis_input not in ["Reguler", "Express"]:
            print("[ERROR] Jenis layanan harus Reguler atau Express!")
        else:
            break

    while True:
        try:
            berat = int(input("Berat cucian (kg): "))
            if berat <= 0:
                print("[ERROR] Berat cucian minimal 1 kg!")
            else:
                break
        except ValueError:
            print("[ERROR] Berat cucian harus berupa angka bulat!")

    subtotal, diskon, total = laundry.hitung_biaya(jenis_input, berat)
    kode = f"LDR-{random.randint(100, 999)}"

    data_baru = {
        "kode": kode,
        "nama": nama,
        "jenis": jenis_input,
        "berat": berat,
        "total": total,
    }
    daftar_cucian.append(data_baru)
    simpan_data(data_baru)

    print("\n=== Ringkasan Nota Laundry ===")
    print(f"Kode Nota      : {kode}")
    print(f"Nama Pelanggan : {nama}")
    print(f"Jenis Layanan  : {jenis_input}")
    print(f"Berat Cucian   : {berat} kg")
    print(f"Subtotal       : Rp{subtotal}")
    print(f"Diskon         : Rp{diskon}")
    print(f"Total Bayar    : Rp{total}")


def lihat_daftar(daftar_cucian):
    if len(daftar_cucian) == 0:
        laundry.pesan_data_kosong()
        return

    print("\n=== Daftar Transaksi Laundry ===")
    total_pendapatan = 0
    nomor = 1
    for item in daftar_cucian:
        print(
            f"{nomor}. [{item['kode']}] {item['nama']} - "
            f"{item['jenis']} ({item['berat']} kg) - Rp{item['total']}"
        )
        total_pendapatan += item["total"]
        nomor += 1

    print("--------------------------------")
    print(f"Jumlah Transaksi : {len(daftar_cucian)}")
    print(f"Total Pendapatan : Rp{total_pendapatan}")


def undi_gratis(daftar_cucian):
    if len(daftar_cucian) == 0:
        print("\n[INFO] Belum ada peserta undian.")
        return

    pemenang = random.choice(daftar_cucian)
    print("\n=== Undian Voucher Cuci Gratis 1 Kg ===")
    print(f"Kode Nota      : {pemenang['kode']}")
    print(f"Nama Pemenang  : {pemenang['nama']}")
    print("Selamat! Voucher berlaku untuk transaksi berikutnya.")


def main():
    daftar_cucian = muat_data()

    while True:
        print("\n=== MENU JASA LAUNDRY KILOAN ===")
        print("1. Tambah Cucian")
        print("2. Lihat Daftar Cucian")
        print("3. Undi Cuci Gratis")
        print("4. Keluar")

        try:
            pilihan = int(input("Pilih menu (1-4): "))
        except ValueError:
            print("[ERROR] Pilihan menu harus berupa angka!")
            continue

        if pilihan == 1:
            tambah_cucian(daftar_cucian)
        elif pilihan == 2:
            lihat_daftar(daftar_cucian)
        elif pilihan == 3:
            undi_gratis(daftar_cucian)
        elif pilihan == 4:
            laundry.pesan_keluar()
            break
        else:
            print("[ERROR] Menu tidak tersedia, pilih angka 1 sampai 4!")


if __name__ == "__main__":
    main()
