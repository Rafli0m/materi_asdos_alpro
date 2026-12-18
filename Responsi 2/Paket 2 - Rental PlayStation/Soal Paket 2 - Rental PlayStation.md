# Soal Responsi / UAS Praktik
**Studi Kasus: Rental PlayStation Sederhana**

---

Sebuah tempat rental PlayStation di dekat kampus membutuhkan program terminal sederhana untuk mencatat penyewaan konsol, menghitung biaya sewa, menyimpan riwayat penyewaan ke file teks, menampilkan rekap pendapatan, serta mengundi satu pemenang voucher main gratis 1 jam.

## 1. Struktur Folder dan File

Buat satu folder bernama `latihan-responsi` dengan struktur sebagai berikut:

```text
latihan-responsi/
├── main.py
├── rental.py
└── sewa.txt
```

## 2. Aturan Perhitungan Harga

- **Tarif sewa konsol per jam:**
  - **PS4:** Rp10.000/jam
  - **PS5:** Rp15.000/jam
- **Ketentuan durasi sewa:** bilangan bulat dengan syarat durasi $\ge 1$ jam.
- **Ketentuan diskon:** potongan **10%** dari subtotal apabila durasi $\ge 4$ jam. Jika durasi $< 4$ jam, diskon bernilai **0%**.
- **Rumus perhitungan:**

```python
subtotal = harga_per_jam * durasi
diskon = int(subtotal * 0.10)  # jika durasi >= 4
diskon = 0                     # jika durasi < 4
total = subtotal - diskon
```

**Tabel contoh perhitungan acuan:**

| Jenis Konsol | Durasi | Subtotal | Diskon | Total Bayar |
| :--- | :--- | :--- | :--- | :--- |
| PS4 | 2 jam | Rp20.000 | Rp0 | Rp20.000 |
| PS5 | 1 jam | Rp15.000 | Rp0 | Rp15.000 |
| PS4 | 4 jam | Rp40.000 | Rp4.000 | Rp36.000 |
| PS5 | 4 jam | Rp60.000 | Rp6.000 | Rp54.000 |

## 3. Spesifikasi Fitur Program (4 Menu)

Ketika program pertama kali dijalankan, program wajib membaca data dari `sewa.txt` ke dalam `list`. Apabila file belum ada, program tetap berjalan dengan `list` kosong tanpa mengalami *crash*. Setelah itu, tampilkan menu berikut secara berulang sampai pengguna memilih **Keluar**:

1. **Tambah Sewa**
   - Meminta input nama penyewa, jenis konsol (`PS4` atau `PS5`), dan durasi sewa dalam jam (bilangan bulat $\ge 1$).
   - Menghitung subtotal, diskon, dan total bayar menggunakan fungsi di `rental.py`.
   - Membuat kode sewa acak menggunakan modul `random` dengan format `RPS-XXX` (`XXX` berupa angka acak pada rentang `100` sampai `999` menggunakan `random.randint(100, 999)`).
   - Menampilkan ringkasan bukti sewa, menambahkan data ke dalam `list`, lalu langsung menyimpan data terbaru ke file `sewa.txt`.
2. **Lihat Daftar Sewa**
   - Jika `list` masih kosong, tampilkan pesan informasi melalui fungsi di `rental.py` bahwa belum ada data penyewaan.
   - Jika sudah ada data, tampilkan seluruh data bernomor mulai dari `1` menggunakan perulangan `for`. Tampilkan kode sewa, nama penyewa, jenis konsol, durasi sewa, dan total bayar untuk setiap data.
   - Di bagian akhir daftar, tampilkan hasil akumulasi berupa **jumlah penyewaan** dan **total pendapatan** (penjumlahan seluruh total bayar).
3. **Undi Main Gratis**
   - Jika `list` masih kosong, tampilkan pesan bahwa belum ada peserta undian.
   - Jika tersedia data, pilih 1 data sewa secara acak menggunakan `random.choice()`, lalu tampilkan kode sewa dan nama pemenangnya. Voucher berlaku untuk 1 jam bermain pada transaksi berikutnya dan tidak mengubah data maupun pendapatan yang sudah tercatat.
4. **Keluar**
   - Menampilkan pesan penutup melalui fungsi di `rental.py` dan menghentikan program dengan rapi.

## 4. Format File Penyimpanan & Penanganan Error

- **Format `sewa.txt`** (satu data sewa per baris, dipisahkan tanda `|`, sertakan `\n` saat menulis, dan bersihkan menggunakan `.strip()` saat membaca):

```text
RPS-420|Raka|PS5|4|54000
RPS-219|Dina|PS4|2|20000
```

- **Penanganan error (`try-except`) wajib mencakup:**
  - `ValueError`: saat pengguna memasukkan teks/huruf pada pilihan menu atau durasi sewa.
  - `FileNotFoundError`: saat file `sewa.txt` belum ditemukan ketika program mulai dijalankan.
- **Validasi kondisi wajib mencegah:**
  - Nama penyewa kosong (hanya menekan Enter atau spasi).
  - Jenis konsol selain `PS4` atau `PS5` (input tidak peka huruf besar/kecil, misal `ps4` atau `ps5`, tetap disarankan diterima).
  - Durasi sewa $\le 0$.
