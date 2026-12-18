# Soal Responsi / UAS Praktik
**Studi Kasus: Jasa Laundry Kiloan Sederhana**

---

Sebuah usaha laundry kiloan di dekat kos mahasiswa membutuhkan program terminal sederhana untuk mencatat cucian masuk, menghitung biaya laundry, menyimpan riwayat transaksi ke file teks, menampilkan rekap pendapatan, serta mengundi satu pemenang voucher cuci gratis 1 kg.

## 1. Struktur Folder dan File

Buat satu folder bernama `latihan-responsi` dengan struktur sebagai berikut:

```text
latihan-responsi/
├── main.py
├── laundry.py
└── cucian.txt
```

## 2. Aturan Perhitungan Harga

- **Tarif laundry per kilogram (kg):**
  - **Reguler:** Rp6.000/kg
  - **Express:** Rp10.000/kg
- **Ketentuan berat cucian:** bilangan bulat dengan syarat berat $\ge 1$ kg.
- **Ketentuan diskon:** potongan **10%** dari subtotal apabila berat $\ge 5$ kg. Jika berat $< 5$ kg, diskon bernilai **0%**.
- **Rumus perhitungan:**

```python
subtotal = harga_per_kg * berat
diskon = int(subtotal * 0.10)  # jika berat >= 5
diskon = 0                     # jika berat < 5
total = subtotal - diskon
```

**Tabel contoh perhitungan acuan:**

| Jenis Layanan | Berat | Subtotal | Diskon | Total Bayar |
| :--- | :--- | :--- | :--- | :--- |
| Reguler | 3 kg | Rp18.000 | Rp0 | Rp18.000 |
| Express | 2 kg | Rp20.000 | Rp0 | Rp20.000 |
| Reguler | 5 kg | Rp30.000 | Rp3.000 | Rp27.000 |
| Express | 6 kg | Rp60.000 | Rp6.000 | Rp54.000 |

## 3. Spesifikasi Fitur Program (4 Menu)

Ketika program pertama kali dijalankan, program wajib membaca data dari `cucian.txt` ke dalam `list`. Apabila file belum ada, program tetap berjalan dengan `list` kosong tanpa mengalami *crash*. Setelah itu, tampilkan menu berikut secara berulang sampai pengguna memilih **Keluar**:

1. **Tambah Cucian**
   - Meminta input nama pelanggan, jenis layanan (`Reguler` atau `Express`), dan berat cucian dalam kg (bilangan bulat $\ge 1$).
   - Menghitung subtotal, diskon, dan total bayar menggunakan fungsi di `laundry.py`.
   - Membuat kode nota acak menggunakan modul `random` dengan format `LDR-XXX` (`XXX` berupa angka acak pada rentang `100` sampai `999` menggunakan `random.randint(100, 999)`).
   - Menampilkan ringkasan bukti nota, menambahkan data ke dalam `list`, lalu langsung menyimpan data terbaru ke file `cucian.txt`.
2. **Lihat Daftar Cucian**
   - Jika `list` masih kosong, tampilkan pesan informasi melalui fungsi di `laundry.py` bahwa belum ada data cucian.
   - Jika sudah ada data, tampilkan seluruh data bernomor mulai dari `1` menggunakan perulangan `for`. Tampilkan kode nota, nama pelanggan, jenis layanan, berat cucian, dan total bayar untuk setiap data.
   - Di bagian akhir daftar, tampilkan hasil akumulasi berupa **jumlah transaksi** dan **total pendapatan** (penjumlahan seluruh total bayar).
3. **Undi Cuci Gratis**
   - Jika `list` masih kosong, tampilkan pesan bahwa belum ada peserta undian.
   - Jika tersedia data, pilih 1 data transaksi secara acak menggunakan `random.choice()`, lalu tampilkan kode nota dan nama pemenangnya. Voucher berlaku untuk cuci gratis 1 kg pada transaksi berikutnya dan tidak mengubah data maupun pendapatan yang sudah tercatat.
4. **Keluar**
   - Menampilkan pesan penutup melalui fungsi di `laundry.py` dan menghentikan program dengan rapi.

## 4. Format File Penyimpanan & Penanganan Error

- **Format `cucian.txt`** (satu data transaksi per baris, dipisahkan tanda `|`, sertakan `\n` saat menulis, dan bersihkan menggunakan `.strip()` saat membaca):

```text
LDR-315|Budi|Express|6|54000
LDR-108|Siti|Reguler|3|18000
```

- **Penanganan error (`try-except`) wajib mencakup:**
  - `ValueError`: saat pengguna memasukkan teks/huruf pada pilihan menu atau berat cucian.
  - `FileNotFoundError`: saat file `cucian.txt` belum ditemukan ketika program mulai dijalankan.
- **Validasi kondisi wajib mencegah:**
  - Nama pelanggan kosong (hanya menekan Enter atau spasi).
  - Jenis layanan selain `Reguler` atau `Express` (input tidak peka huruf besar/kecil, misal `reguler` atau `express`, tetap disarankan diterima).
  - Berat cucian $\le 0$.
