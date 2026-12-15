# MODUL PRAKTIKUM ALGORITMA DAN PEMROGRAMAN
## Pertemuan 10: Operasi File Eksternal (`.txt`) pada Python

---

## A. Tujuan Pembelajaran

Setelah mempelajari modul ini, mahasiswa diharapkan mampu:
1. Memahami konsep penyimpanan data secara persisten menggunakan file eksternal bertipe `.txt`.
2. Membuka dan menutup file secara aman menggunakan pernyataan `with open(...)`.
3. Membedakan fungsi mode akses file `"r"`, `"w"`, dan `"a"`.
4. Membaca isi file teks menggunakan `readlines()` serta menulis data menggunakan `write()`.
5. Mengolah isi file baris per baris menggunakan `.strip()`, `.split()`, dan perulangan `for`.
6. Membangun program berbasis menu interaktif yang terhubung dengan file teks eksternal.

---

## B. Dasar Teori

### 1. Mengapa Menggunakan File Eksternal?
Variabel yang dibuat di dalam program Python disimpan di memori sementara (RAM). Ketika program selesai dijalankan, seluruh data di variabel tersebut akan hilang. Agar data tetap tersimpan dan dapat dibaca kembali saat program dijalankan ulang, kita dapat menyimpannya ke dalam **file eksternal**, salah satunya file teks (`.txt`).

### 2. Membuka File dengan `with open(...)`
Sintaks dasar untuk membuka file di Python adalah:

```python
with open("nama_file.txt", "mode") as file:
    # proses membaca atau menulis file
```

Penggunaan blok `with` sangat disarankan karena Python akan **otomatis menutup file** (`file.close()`) setelah blok selesai dijalankan, sehingga mencegah kebocoran memori atau file terkunci.

### 3. Mode Akses File

| Mode | Nama | Penjelasan | Jika File Belum Ada | Jika File Sudah Ada |
| :---: | :--- | :--- | :--- | :--- |
| `"r"` | Read | Membaca isi file saja. | Error (`FileNotFoundError`) | Membaca dari awal file |
| `"w"` | Write | Menulis ke file (menimpa isi lama). | Membuat file baru | **Menghapus seluruh isi lama**, lalu menulis baru |
| `"a"` | Append | Menambahkan data di akhir file. | Membuat file baru | Menambahkan di baris akhir tanpa menghapus isi lama |

### 4. Method Membaca dan Menulis File

| Method | Fungsi | Tipe Hasil |
| :--- | :--- | :--- |
| `file.readlines()` | Membaca seluruh baris isi file ke dalam sebuah `list` | `list` of `str` |
| `file.write(teks)` | Menulis string ke dalam file | `int` (jumlah karakter) |

Contoh hasil dari `file.readlines()` ketika membaca `tamu.txt`:
```python
['Budi Santoso\n', 'Siti Aminah\n', 'Andi Pratama\n']
```
Setiap elemen pada list mewakili satu baris di dalam file dan biasanya diakhiri karakter baris baru (`\n`).

### 5. Pengolahan String & Perulangan `for`
Saat membaca file menggunakan `readlines()`, setiap baris umumnya masih memiliki karakter baris baru (`\n`) di bagian akhir.
- **`.strip()`**: menghapus spasi di awal/akhir dan karakter `\n`.
- **`.split(",")`**: memecah string menjadi list berdasarkan tanda pemisah (misalnya koma `,`).
- **`for baris in list_data:`**: menelusuri setiap baris hasil `readlines()` secara langsung.

```python
with open("tamu.txt", "r") as file:
    list_tamu = file.readlines()
    for tamu in list_tamu:
        print(tamu.strip())
```

---

## C. Praktik Terbimbing

### Contoh 1: Program Dasar Baca & Tambah File Teks (`mahasiswa.txt`)
Program ini menampilkan menu berulang untuk membaca dan menambah daftar nama mahasiswa (satu nama per baris).

**Contoh isi `mahasiswa.txt`:**
```text
Rina Kusuma
Dimas Saputra
```

**Kode Program:**
```python
def cetak_menu():
    # Tampilkan pilihan menu yang bisa dipilih pengguna.
    print("\n1. Tampilkan nama")
    print("2. Tambahkan nama")
    print("3. Keluar")

def tampilkan_nama():
    # Mode "r" digunakan untuk membaca isi file mahasiswa.txt.
    with open("mahasiswa.txt", "r") as file:
        # readlines() membaca seluruh baris di dalam file ke dalam list.
        list_mahasiswa = file.readlines()
        # Setiap baris berisi satu nama; strip() menghapus karakter baris baru.
        for mahasiswa in list_mahasiswa:
            print(mahasiswa.strip())

def tambahkan_nama(nama):
    # Mode "a" menambahkan data ke akhir file tanpa menghapus isi sebelumnya.
    with open("mahasiswa.txt", "a") as file:
        # Karakter \n memastikan nama berikutnya ditulis pada baris baru.
        file.write(f"{nama}\n")

# Perulangan menu terus berjalan sampai pengguna memilih untuk keluar.
while True:
    cetak_menu()
    menu = input("Masukan menu [1-3] : ")

    # Menu 1: membaca dan menampilkan seluruh nama mahasiswa dari file.
    if menu == "1":
        tampilkan_nama()

    # Menu 2: meminta nama baru dari pengguna lalu menyimpannya ke file.
    elif menu == "2":
        nama_baru = input("Masukan nama baru : ")
        tambahkan_nama(nama_baru)

    # Menu 3: menghentikan perulangan dengan break untuk keluar dari program.
    elif menu == "3":
        break

    # Tangani masukan selain pilihan menu yang tersedia.
    else:
        print("\nPilihan tidak valid")
```

---

### Contoh 2: Mengolah Data Terstruktur (`data_mahasiswa.txt` & `Mahasiswa.py`)
Jika satu baris menyimpan lebih dari satu informasi (misalnya `Nama,Nilai`), kita gunakan `.split(",")` untuk memisahkan datanya.

**Contoh isi `data_mahasiswa.txt`:**
```text
Budi Santoso,85
Siti Aminah,92
Andi Pratama,68
Dewi Lestari,78
Rizky Ramadhan,55
```

**Potongan cara memproses data:**
```python
with open("data_mahasiswa.txt", "r") as file:
    list_mahasiswa = file.readlines()
    nomor = 1
    for baris in list_mahasiswa:
        # strip() menghapus \n, lalu split(",") memisahkan nama dan nilai.
        data = baris.strip().split(",")
        nama = data[0]
        nilai = int(data[1])

        if nilai >= 70:
            status = "Lulus"
        else:
            status = "Tidak Lulus"

        print(f"{nomor}. {nama} | Nilai: {nilai} | Status: {status}")
        nomor += 1
```

Implementasi lengkap program menu rekap nilai (tampilkan data, tambah data, dan hitung rata-rata nilai) tersedia pada file `Mahasiswa.py`.

---

## D. Contoh Pengerjaan Studi Kasus: Buku Tamu (`buku_tamu.py`)

### Deskripsi Soal
Buatlah program Python untuk mencatat dan menampilkan daftar pengunjung (buku tamu) sebuah acara menggunakan file teks `tamu.txt` (satu nama per baris) dengan ketentuan:
1. Tampilkan menu: tampilkan daftar pengunjung, tambahkan pengunjung baru, atau keluar.
2. Program berjalan berulang kali sampai pengguna memilih keluar.
3. Buat fungsi `cetak_menu()`, `tampilkan_tamu()` (mode `"r"`), dan `tambahkan_tamu(nama)` (mode `"a"`).
4. Jika pilihan menu tidak tersedia, tampilkan pesan bahwa pilihan tidak valid.

### File Data Awal (`tamu.txt`)
```text
Budi Santoso
Siti Aminah
Andi Pratama
```

### Penyelesaian (`buku_tamu.py`)
```python
def cetak_menu():
    # Tampilkan pilihan menu yang bisa dipilih pengguna.
    print("\n1. Tampilkan daftar pengunjung")
    print("2. Tambahkan pengunjung baru")
    print("3. Keluar")

def tampilkan_tamu():
    # Mode "r" digunakan untuk membaca isi file tamu.txt.
    with open("tamu.txt", "r") as file:
        # readlines() membaca seluruh baris di dalam file ke dalam list.
        list_tamu = file.readlines()
        # Setiap baris berisi satu nama; strip() menghapus karakter baris baru.
        for tamu in list_tamu:
            print(tamu.strip())

def tambahkan_tamu(nama):
    # Mode "a" menambahkan data ke akhir file tanpa menghapus isi sebelumnya.
    with open("tamu.txt", "a") as file:
        # Karakter \n memastikan nama berikutnya ditulis pada baris baru.
        file.write(f"{nama}\n")

# Perulangan menu terus berjalan sampai pengguna memilih untuk keluar.
while True:
    cetak_menu()
    menu = input("Masukan menu [1-3] : ")

    # Menu 1: membaca dan menampilkan seluruh nama pengunjung dari file.
    if menu == "1":
        tampilkan_tamu()

    # Menu 2: meminta nama pengunjung baru dari pengguna lalu menyimpannya ke file.
    elif menu == "2":
        nama_baru = input("Masukan nama pengunjung baru : ")
        tambahkan_tamu(nama_baru)

    # Menu 3: menghentikan perulangan dengan break untuk keluar dari program.
    elif menu == "3":
        break

    # Tangani masukan selain pilihan menu yang tersedia.
    else:
        print("\nPilihan tidak valid")
```

### Contoh Keluaran Program
```text
1. Tampilkan daftar pengunjung
2. Tambahkan pengunjung baru
3. Keluar
Masukan menu [1-3] : 1
Budi Santoso
Siti Aminah
Andi Pratama

1. Tampilkan daftar pengunjung
2. Tambahkan pengunjung baru
3. Keluar
Masukan menu [1-3] : 2
Masukan nama pengunjung baru : Dewi Lestari

1. Tampilkan daftar pengunjung
2. Tambahkan pengunjung baru
3. Keluar
Masukan menu [1-3] : 1
Budi Santoso
Siti Aminah
Andi Pratama
Dewi Lestari

1. Tampilkan daftar pengunjung
2. Tambahkan pengunjung baru
3. Keluar
Masukan menu [1-3] : 3
```

---

## E. Latihan Mandiri

### Latihan 1 — Daftar Belanja (`belanja.txt`)
Buat program pencatat daftar belanja dengan ketentuan:
- File penyimpanan: `belanja.txt` (satu nama barang per baris).
- Fungsi `cetak_menu()`, `tampilkan_belanja()` (tampilkan satu barang per baris beserta nomor urutnya), `tambahkan_belanja(barang)`, dan `hitung_jumlah_barang()`.

### Latihan 2 — Fitur Pencarian Buku Tamu (`tamu.txt`)
Modifikasi program `buku_tamu.py` dengan menambahkan menu baru:
- **Menu 3: Cari pengunjung** → buat fungsi `cari_tamu(kata_kunci)` yang membaca `tamu.txt` dan menampilkan nama pengunjung yang mengandung `kata_kunci` (tidak peka huruf besar/kecil menggunakan `.lower()`).
- Pindahkan menu **Keluar** menjadi **Menu 4**.

### Latihan 3 — Rekap Daftar Produk (`produk.txt`)
Buat program untuk mengelola daftar produk dengan format `NamaProduk,Harga` di dalam `produk.txt`, misalnya:
```text
Buku Tulis,5000
Pulpen,3000
Penggaris,4000
```
Sediakan menu:
1. Tampilkan seluruh produk beserta harganya.
2. Tambahkan produk dan harga baru.
3. Hitung total harga seluruh produk.
4. Keluar.

---

## F. Kesalahan Umum (Common Pitfalls)

1. **`FileNotFoundError` saat membaca file (`"r"`)**
   - **Penyebab:** File `.txt` belum dibuat atau terminal tidak dijalankan di folder yang sama dengan file `.py` dan `.txt`.
   - **Solusi:** Pastikan file `.txt` berada di folder yang sama dengan program Python, lalu jalankan program dari folder tersebut.
2. **Data baru menempel di baris yang sama**
   - **Penyebab:** Lupa menambahkan `\n` pada `file.write(f"{nama}\n")`.
   - **Solusi:** Selalu akhiri setiap baris yang ditulis dengan `\n`.
3. **Isi file lama terhapus saat menambah data**
   - **Penyebab:** Menggunakan mode `"w"` alih-alih `"a"`.
   - **Solusi:** Gunakan `"a"` (append) untuk menambah data baru tanpa menghapus data sebelumnya.
4. **Baris kosong ganda saat mencetak isi file**
   - **Penyebab:** Baris dari `readlines()` sudah mengandung `\n`, lalu `print()` menambahkan `\n` lagi.
   - **Solusi:** Gunakan `.strip()` sebelum mencetak baris.
