import random
import rental

NAMA_FILE = "sewa.txt"


def muat_data():
    """Membaca data awal dari sewa.txt ke dalam list."""
    daftar_sewa = []
    try:
        with open(NAMA_FILE, "r") as file:
            for baris in file:
                baris = baris.strip()
                if baris != "":
                    bagian = baris.split("|")
                    data = {
                        "kode": bagian[0],
                        "nama": bagian[1],
                        "konsol": bagian[2],
                        "durasi": int(bagian[3]),
                        "total": int(bagian[4]),
                    }
                    daftar_sewa.append(data)
    except FileNotFoundError:
        pass
    return daftar_sewa


def simpan_data(data):
    """Menambahkan satu data sewa terbaru ke file sewa.txt."""
    with open(NAMA_FILE, "a") as file:
        baris = f"{data['kode']}|{data['nama']}|{data['konsol']}|{data['durasi']}|{data['total']}\n"
        file.write(baris)


def tambah_sewa(daftar_sewa):
    print("\n--- Tambah Data Penyewaan ---")

    while True:
        nama = input("Nama penyewa: ").strip()
        if nama == "":
            print("[ERROR] Nama penyewa tidak boleh kosong!")
        else:
            break

    while True:
        konsol_input = input("Jenis konsol (PS4/PS5): ").strip().upper()
        if konsol_input not in ["PS4", "PS5"]:
            print("[ERROR] Jenis konsol harus PS4 atau PS5!")
        else:
            break

    while True:
        try:
            durasi = int(input("Durasi sewa (jam): "))
            if durasi <= 0:
                print("[ERROR] Durasi sewa minimal 1 jam!")
            else:
                break
        except ValueError:
            print("[ERROR] Durasi sewa harus berupa angka bulat!")

    subtotal, diskon, total = rental.hitung_biaya(konsol_input, durasi)
    kode = f"RPS-{random.randint(100, 999)}"

    data_baru = {
        "kode": kode,
        "nama": nama,
        "konsol": konsol_input,
        "durasi": durasi,
        "total": total,
    }
    daftar_sewa.append(data_baru)
    simpan_data(data_baru)

    print("\n=== Ringkasan Bukti Sewa ===")
    print(f"Kode Sewa    : {kode}")
    print(f"Nama Penyewa : {nama}")
    print(f"Jenis Konsol : {konsol_input}")
    print(f"Durasi Sewa  : {durasi} jam")
    print(f"Subtotal     : Rp{subtotal}")
    print(f"Diskon       : Rp{diskon}")
    print(f"Total Bayar  : Rp{total}")


def lihat_daftar(daftar_sewa):
    if len(daftar_sewa) == 0:
        rental.pesan_data_kosong()
        return

    print("\n=== Daftar Penyewaan PlayStation ===")
    total_pendapatan = 0
    nomor = 1
    for item in daftar_sewa:
        print(
            f"{nomor}. [{item['kode']}] {item['nama']} - "
            f"{item['konsol']} ({item['durasi']} jam) - Rp{item['total']}"
        )
        total_pendapatan += item["total"]
        nomor += 1

    print("------------------------------------")
    print(f"Jumlah Penyewaan : {len(daftar_sewa)}")
    print(f"Total Pendapatan : Rp{total_pendapatan}")


def undi_gratis(daftar_sewa):
    if len(daftar_sewa) == 0:
        print("\n[INFO] Belum ada peserta undian.")
        return

    pemenang = random.choice(daftar_sewa)
    print("\n=== Undian Voucher Main Gratis 1 Jam ===")
    print(f"Kode Sewa     : {pemenang['kode']}")
    print(f"Nama Pemenang : {pemenang['nama']}")
    print("Selamat! Voucher berlaku untuk transaksi berikutnya.")


def main():
    daftar_sewa = muat_data()

    while True:
        print("\n=== MENU RENTAL PLAYSTATION ===")
        print("1. Tambah Sewa")
        print("2. Lihat Daftar Sewa")
        print("3. Undi Main Gratis")
        print("4. Keluar")

        try:
            pilihan = int(input("Pilih menu (1-4): "))
        except ValueError:
            print("[ERROR] Pilihan menu harus berupa angka!")
            continue

        if pilihan == 1:
            tambah_sewa(daftar_sewa)
        elif pilihan == 2:
            lihat_daftar(daftar_sewa)
        elif pilihan == 3:
            undi_gratis(daftar_sewa)
        elif pilihan == 4:
            rental.pesan_keluar()
            break
        else:
            print("[ERROR] Menu tidak tersedia, pilih angka 1 sampai 4!")


if __name__ == "__main__":
    main()
