def tambah(buku, item):
    buku.append(item)
    print(f"{item} berhasil Ditambahkan")

def hapus(buku, item):
    if item in buku:
        buku.remove(item)
        print(f"{item} Berhasil di hapus")
    else:
        print(f"Buku {item} Tidak ditemukan di dalam rak buku")