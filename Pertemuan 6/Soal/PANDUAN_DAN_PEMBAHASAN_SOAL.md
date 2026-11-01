# PANDUAN PRAKTIKUM & KUNCI JAWABAN LENGKAP
## ALGORITMA DAN PEMROGRAMAN - PERTEMUAN 6 (LIST & PERULANGAN FOR)

---

## 📚 DAFTAR ISI & STRUKTUR FILE
1. [Struktur File Proyek](#struktur-file-proyek)
2. [Ringkasan Materi Pertemuan 6](#ringkasan-materi-pertemuan-6)
   - Pengenalan List & Indexing (`pengenalan_list.py`)
   - Operasi Dasar List: `.append()`, `.remove()`, `len()` (`manbahkan_list.py`)
   - Perulangan `for` pada List & `range()`
   - Aplikasi CRUD Sederhana Berbasis Menu (`main.py` & `latihan2.py`)
3. [Kunci Jawaban & Pembahasan 20 Soal Praktikum (Soal 61 - 80)](#kunci-jawaban--pembahasan-20-soal-praktikum-soal-61---80)
   - [Bagian 1: Dasar List, Indexing, & Manipulasi Data (Soal 61 - 65)](#bagian-1-dasar-list-indexing--manipulasi-data-soal-61---65)
   - [Bagian 2: Perulangan `for`, `range()`, & Akumulator (Soal 66 - 73)](#bagian-2-perulangan-for-range--akumulator-soal-66---73)
   - [Bagian 3: Kolaborasi Fungsi, List, & Perulangan (Soal 74 - 77)](#bagian-3-kolaborasi-fungsi-list--perulangan-soal-74---77)
   - [Bagian 4: Studi Kasus Program Menu Interaktif (Soal 78 - 80)](#bagian-4-studi-kasus-program-menu-interaktif-soal-78---80)

---

## 📁 STRUKTUR FILE PROYEK

```text
Pertemuan 6/
│
├── pengenalan_list.py                # Kode materi: Pembuatan list & akses indeks
├── manbahkan_list.py                 # Kode materi: .append(), .remove(), len(), & for
├── main.py                           # Kode materi: Program manajemen buku berbasis menu
├── latihan2.py                       # Kode materi: Program manajemen barang berbasis menu
│
└── Soal/
    ├── soal.pdf                      # Dokumen 20 soal latihan (Soal 61 - 80)
    ├── soal_61.py                    # Soal 61: Menampilkan Daftar Menu Warung
    ├── soal_62.py                    # Soal 62: Pemenang Lomba Lari
    ├── soal_63.py                    # Soal 63: Pergantian Petugas Piket Kelas
    │   ...                           # (Setiap soal memiliki file mandiri terpisah)
    ├── soal_79.py                    # Soal 79: Program Manajemen Antrean Servis Motor
    ├── soal_80.py                    # Soal 80: Program Manajemen Inventaris Alat Laboratorium
    └── PANDUAN_DAN_PEMBAHASAN_SOAL.md# Panduan belajar & pembahasan lengkap ini
```

---

## 💡 RINGKASAN MATERI PERTEMUAN 6

### 1. Pengenalan List & Indexing
- **Definisi:** `list` adalah struktur data di Python yang mampu menyimpan banyak nilai dalam satu variabel, ditulis menggunakan tanda kurung siku `[...]`.
- **Indeks (Index):** Posisi elemen di dalam list selalu dimulai dari angka **`0`** (indeks ke-0 untuk elemen pertama, indeks ke-1 untuk elemen kedua, dst.).
- **Mengubah Elemen (Mutable):** Isi list bersifat *mutable* (dapat diubah langsung) dengan cara mengakses indeksnya: `nama_list[indeks] = nilai_baru`.

### 2. Operasi Dasar List (`.append()`, `.remove()`, `len()`)
- **`.append(item)`:** Menambahkan satu elemen baru ke posisi paling akhir (belakang) di dalam list.
- **`.remove(item)`:** Menghapus elemen tertentu dari list berdasarkan nilainya. *(Tips: Gunakan pengecekan `if item in nama_list:` sebelum `.remove()` pada program interaktif agar tidak memicu `ValueError` jika data tidak ditemukan).*
- **`len(nama_list)`:** Menghitung jumlah total elemen yang ada di dalam list.

### 3. Perulangan `for` pada List & `range()`
- **Iterasi Elemen List (`for item in nama_list:`):** Membaca setiap isi list satu per satu dari awal hingga akhir secara otomatis.
- **Fungsi `range(start, stop)`:** Menghasilkan deretan bilangan bulat mulai dari `start` hingga **`stop - 1`**. Contoh: `range(1, 6)` menghasilkan angka `1, 2, 3, 4, 5` (angka 6 tidak ikut dicetak).

---

## 📝 KUNCI JAWABAN & PEMBAHASAN 20 SOAL PRAKTIKUM (SOAL 61 - 80)

### BAGIAN 1: Dasar List, Indexing, & Manipulasi Data (Soal 61 - 65)

#### 🔹 Soal 61: Menampilkan Daftar Menu Warung (`soal_61.py`)
- **Konsep:** Pembuatan variabel bertipe `list` dan menampilkannya secara utuh dengan `print()`.
- **Kode Kunci:**
  ```python
  daftar_menu = ["nasi goreng", "mie ayam", "soto ayam"]
  print(daftar_menu)
  ```
- **Penjelasan:** Saat kita memanggil `print(daftar_menu)`, Python akan menampilkan seluruh elemen list lengkap dengan kurung sikunya: `['nasi goreng', 'mie ayam', 'soto ayam']`.

#### 🔹 Soal 62: Pemenang Lomba Lari (`soal_62.py`)
- **Konsep:** Mengakses elemen spesifik di dalam list menggunakan nomor indeks dan menampilkannya dengan *f-string*.
- **Kode Kunci:**
  ```python
  daftar_juara = ["fahmi", "raja", "rafli"]
  print(f"Juara Pertama: {daftar_juara[0]}")
  print(f"Juara Kedua: {daftar_juara[1]}")
  ```
- **Penjelasan:** Karena indeks list dimulai dari `0`, maka juara pertama (`"fahmi"`) berada di `daftar_juara[0]` dan juara kedua (`"raja"`) berada di `daftar_juara[1]`.

#### 🔹 Soal 63: Pergantian Petugas Piket Kelas (`soal_63.py`)
- **Konsep:** Memperbarui (*update*) nilai elemen list pada indeks tertentu.
- **Kode Kunci:**
  ```python
  petugas_piket = ["fahmi", "raja", "rafli"]
  petugas_piket[0] = "rusli"
  print(petugas_piket)
  ```
- **Penjelasan:** Baris `petugas_piket[0] = "rusli"` menimpa data lama pada indeks ke-0 (`"fahmi"`) menjadi `"rusli"`, sehingga hasil akhirnya adalah `['rusli', 'raja', 'rafli']`.

#### 🔹 Soal 64: Menambah Peserta Kursus Baru (`soal_64.py`)
- **Konsep:** Menambahkan data baru dari `input()` pengguna ke akhir list menggunakan metode `.append()`.
- **Kode Kunci:**
  ```python
  daftar_peserta = ["andi", "budi", "citra"]
  peserta_baru = input("Masukkan nama peserta baru: ")
  daftar_peserta.append(peserta_baru)
  print(daftar_peserta)
  ```
- **Penjelasan:** Nilai string yang diketik pengguna disimpan di `peserta_baru`, lalu `.append(peserta_baru)` memasukkannya ke urutan paling belakang dari `daftar_peserta`.

#### 🔹 Soal 65: Membatalkan Pesanan Makanan (`soal_65.py`)
- **Konsep:** Menghapus elemen dari list berdasarkan nilai input pengguna menggunakan metode `.remove()`.
- **Kode Kunci:**
  ```python
  pesanan = ["kopi", "roti", "kentang"]
  batal = input("Masukkan nama makanan yang ingin dibatalkan: ")
  pesanan.remove(batal)
  print(pesanan)
  ```
- **Penjelasan:** Metode `.remove(batal)` mencari elemen di dalam `pesanan` yang nilainya sama dengan isi variabel `batal` lalu menghapusnya dari list.

---

### BAGIAN 2: Perulangan `for`, `range()`, & Akumulator (Soal 66 - 73)

#### 🔹 Soal 66: Cetak Nomor Kupon Undian (`soal_66.py`)
- **Konsep:** Perulangan `for` dengan fungsi `range(1, 6)`.
- **Kode Kunci:**
  ```python
  for nomor in range(1, 6):
      print(f"Kupon Undian ke-{nomor}")
  ```
- **Penjelasan:** `range(1, 6)` menghasilkan angka mulai dari `1` sampai sebelum `6` (yaitu `1, 2, 3, 4, 5`). Variabel `nomor` akan berganti nilai di tiap putaran dan dicetak dengan *f-string*.

#### 🔹 Soal 67: Cetak Daftar Barang Gudang (`soal_67.py`)
- **Konsep:** Iterasi langsung pada elemen-elemen list menggunakan `for`.
- **Kode Kunci:**
  ```python
  list_barang = ["radio", "kertas", "kursi"]
  for barang in list_barang:
      print(f"Barang: {barang}")
  ```
- **Penjelasan:** Pada setiap iterasi, variabel `barang` otomatis berisi elemen dari `list_barang` secara berurutan (`"radio"`, lalu `"kertas"`, lalu `"kursi"`).

#### 🔹 Soal 68: Pengingat Pemeriksaan Suhu Ruangan (`soal_68.py`)
- **Konsep:** Perulangan `for` dengan `range(0, 4)` dimulai dari angka 0.
- **Kode Kunci:**
  ```python
  for jam in range(0, 4):
      print(f"Pemeriksaan suhu jam ke-{jam}")
  ```
- **Penjelasan:** `range(0, 4)` menghasilkan 4 angka berurutan mulai dari `0` hingga `3` (`0, 1, 2, 3`), sesuai jadwal pemeriksaan dari jam ke-0 sampai jam ke-3.

#### 🔹 Soal 69: Menjumlahkan Harga Belanjaan di List (`soal_69.py`)
- **Konsep:** Pola variabel akumulator (`total_harga = 0`) di dalam perulangan `for`.
- **Kode Kunci:**
  ```python
  daftar_harga = [12000, 15000, 8000]
  total_harga = 0
  for harga in daftar_harga:
      total_harga = total_harga + harga
  print(f"Total Harga Belanjaan: Rp{total_harga}")
  ```
- **Penjelasan:** `total_harga` diawali dengan `0`. Di setiap putaran, harga barang ditambahkan ke `total_harga` (`0 + 12000 = 12000` -> `12000 + 15000 = 27000` -> `27000 + 8000 = 35000`).

#### 🔹 Soal 70: Pembaruan dan Cetak Daftar Tamu (`soal_70.py`)
- **Konsep:** Kombinasi pengubahan elemen list berdasarkan indeks dan pencetakan dengan `for`.
- **Kode Kunci:**
  ```python
  daftar_tamu = ["doni", "eka", "fajar"]
  daftar_tamu[1] = "gilang"
  for tamu in daftar_tamu:
      print(tamu)
  ```
- **Penjelasan:** Tamu kedua (`"eka"`) berada pada indeks ke-1. Setelah diubah menjadi `"gilang"`, perulangan `for` mencetak `"doni"`, `"gilang"`, dan `"fajar"` baris demi baris.

#### 🔹 Soal 71: Pendaftaran Tiga Anggota Kelompok (`soal_71.py`)
- **Konsep:** Mengisi list kosong (`[]`) secara berulang menggunakan kombinasi `for ... in range()` dan `.append()`.
- **Kode Kunci:**
  ```python
  anggota_kelompok = []
  for urutan in range(0, 3):
      nama_anggota = input(f"Masukkan nama anggota ke-{urutan + 1}: ")
      anggota_kelompok.append(nama_anggota)
  print(anggota_kelompok)
  ```
- **Penjelasan:** Perulangan berjalan 3 kali (`urutan` bernilai `0, 1, 2`). Setiap kali pengguna memasukkan nama, `.append()` menyimpannya ke `anggota_kelompok`.

#### 🔹 Soal 72: Penyaringan Nilai Praktikum yang Lulus (`soal_72.py`)
- **Konsep:** Menyaring (*filtering*) elemen list menggunakan percabangan `if` di dalam perulangan `for`.
- **Kode Kunci:**
  ```python
  daftar_nilai = [80, 65, 90, 70, 85]
  for nilai in daftar_nilai:
      if nilai >= 75:
          print(f"Nilai {nilai}: Lulus")
  ```
- **Penjelasan:** Setiap angka di `daftar_nilai` diperiksa oleh kondisi `if nilai >= 75:`. Hanya nilai yang memenuhi syarat (`80`, `90`, dan `85`) yang dicetak ke layar.

#### 🔹 Soal 73: Penambahan dan Perhitungan Total Berat Paket (`soal_73.py`)
- **Konsep:** Menggabungkan input bertipe `int`, `.append()`, dan penjumlahan akumulator dengan `for`.
- **Kode Kunci:**
  ```python
  berat_paket = [3, 5, 2]
  paket_baru = int(input("Masukkan berat paket baru (kg): "))
  berat_paket.append(paket_baru)

  total_berat = 0
  for berat in berat_paket:
      total_berat = total_berat + berat
  print(f"Total berat seluruh paket: {total_berat} kg")
  ```
- **Penjelasan:** Input harus dikonversi menjadi bilangan bulat dengan `int()` agar bisa dijumlahkan secara matematis bersama elemen-elemen `berat_paket` lainnya.

---

### BAGIAN 3: Kolaborasi Fungsi, List, & Perulangan (Soal 74 - 77)

#### 🔹 Soal 74: Fungsi Cetak Daftar Hadir Mahasiswa (`soal_74.py`)
- **Konsep:** Membungkus perulangan `for` pencetak list ke dalam fungsi prosedural (tanpa parameter dan tanpa return).
- **Kode Kunci:**
  ```python
  daftar_hadir = ["fahmi", "raja", "shabrina"]

  def cetak_kehadiran():
      for nama in daftar_hadir:
          print(nama)

  cetak_kehadiran()
  ```
- **Penjelasan:** Fungsi `cetak_kehadiran()` membaca list `daftar_hadir` dan mencetak setiap nama ketika fungsi tersebut dipanggil.

#### 🔹 Soal 75: Fungsi Hitung Total Donasi dari List (`soal_75.py`)
- **Konsep:** Fungsi dengan parameter berupa `list` dan mengembalikan nilai (`return`) hasil akumulasi.
- **Kode Kunci:**
  ```python
  def hitung_total_donasi(list_donasi):
      total = 0
      for nominal in list_donasi:
          total = total + nominal
      return total

  hasil_donasi = hitung_total_donasi([20000, 50000, 30000])
  print(f"Total Donasi: Rp{hasil_donasi}")
  ```
- **Penjelasan:** List `[20000, 50000, 30000]` dikirim sebagai argumen ke parameter `list_donasi`. Fungsi menjumlahkan seluruh isinya (`100000`) dan mengembalikannya melalui `return total`.

#### 🔹 Soal 76: Pembaruan Koleksi Buku Perpustakaan Mini (`soal_76.py`)
- **Konsep:** Menjalankan operasi `.append()`, `.remove()`, dan perulangan `for` secara berurutan.
- **Kode Kunci:**
  ```python
  koleksi_buku = ["komik", "novel", "kamus"]
  koleksi_buku.append("ensiklopedia")
  koleksi_buku.remove("novel")

  for buku in koleksi_buku:
      print(buku)
  ```
- **Penjelasan:** Awalnya list berisi 3 buku. Setelah `"ensiklopedia"` ditambahkan dan `"novel"` dihapus, isi list menjadi `["komik", "kamus", "ensiklopedia"]`, yang kemudian dicetak satu per satu.

#### 🔹 Soal 77: Cetak Tabel Perkalian dengan `range()` (`soal_77.py`)
- **Konsep:** Operasi aritmatika di dalam perulangan `for ... in range(1, 6)`.
- **Kode Kunci:**
  ```python
  angka = int(input("Masukkan sebuah bilangan bulat: "))
  for pengali in range(1, 6):
      hasil = angka * pengali
      print(f"{angka} x {pengali} = {hasil}")
  ```
- **Penjelasan:** Variabel `pengali` bergerak dari `1` sampai `5`. Pada tiap putaran, program menghitung `angka * pengali` dan mencetaknya dalam format tabel perkalian.

---

### BAGIAN 4: Studi Kasus Program Menu Interaktif (Soal 78 - 80)

#### 🔹 Soal 78: Program Manajemen Catatan Belanja (`soal_78.py`)
- **Konsep:** Perulangan `while True` dengan 3 menu untuk melihat isi list (`for`), menambah item (`.append()`), dan keluar (`break`).
- **Penjelasan Alur:**
  - `daftar_belanja = ["beras", "telur"]` didefinisikan di luar `while True` agar datanya tidak ter-reset setiap kali menu berulang.
  - Pilihan `"1"` mencetak seluruh barang menggunakan `for`.
  - Pilihan `"2"` meminta input nama barang baru dan menyimpannya dengan `.append()`.
  - Pilihan `"3"` menghentikan perulangan dengan `break`.

#### 🔹 Soal 79: Program Manajemen Antrean Servis Motor (`soal_79.py`)
- **Konsep:** Aplikasi CRUD sederhana menggunakan fungsi `cetak_menu()`, `while True`, `for`, `.append()`, `.remove()`, dan `break`.
- **Penjelasan Alur:**
  - Memiliki list awal `list_antrean = ["fahmi", "raja"]` dan fungsi `cetak_menu()`.
  - Menu `"1"`: Menampilkan daftar antrean dengan perulangan `for`.
  - Menu `"2"`: Menambahkan pelanggan baru ke antrean dengan `.append()`.
  - Menu `"3"`: Menghapus pelanggan yang sudah dilayani dengan `.remove()`.
  - Menu `"4"`: Menghentikan aplikasi dengan `break`.
  - Input lainnya: Mencetak `"Menu tidak valid"`.

#### 🔹 Soal 80: Program Manajemen Inventaris Alat Laboratorium (`soal_80.py`)
- **Konsep:** Aplikasi manajemen inventaris lengkap dengan fungsi `cetak_menu()`, `while True`, `for`, `.append()`, `.remove()`, dan validasi menu.
- **Penjelasan Alur:**
  - Menggunakan list awal `list_alat = ["proyektor", "kabel"]`.
  - Di setiap putaran `while True`, fungsi `cetak_menu()` dipanggil untuk menampilkan judul dan 4 opsi menu.
  - Pilihan `"1"` menampilkan setiap alat dengan `for alat in list_alat:`, pilihan `"2"` menambah alat baru dengan `.append()`, pilihan `"3"` menghapus alat dengan `.remove()`, pilihan `"4"` keluar dengan `break`, dan pilihan di luar `1-4` menampilkan `"Menu tidak valid"`.

---

## 🚀 CARA MENJALANKAN KODE DI TERMINAL

Pastikan terminal berada di direktori `Pertemuan 6`, lalu jalankan file soal yang diinginkan:

```bash
python Soal/soal_61.py
python Soal/soal_62.py
python Soal/soal_75.py
python Soal/soal_80.py
```
