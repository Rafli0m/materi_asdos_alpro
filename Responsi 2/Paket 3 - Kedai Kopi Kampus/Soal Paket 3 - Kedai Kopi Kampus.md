# Soal Responsi / UAS Praktik
**Studi Kasus: Kedai Kopi Kampus Sederhana**

---

Sebuah kedai kopi di area kampus membutuhkan program terminal sederhana untuk mencatat pesanan minuman mahasiswa, menghitung total pembayaran, menyimpan riwayat pesanan ke file teks, menampilkan rekap penjualan, serta mengundi satu pemenang voucher gratis 1 cup kopi.

## 1. Struktur Folder dan File

Buat satu folder bernama `latihan-responsi` dengan struktur sebagai berikut:

```text
latihan-responsi/
├── main.py
├── kopi.py
└── pesanan.txt
```

## 2. Aturan Perhitungan Harga

- **Harga minuman per cup:**
  - **Americano:** Rp15.000/cup
  - **Latte:** Rp20.000/cup
- **Ketentuan jumlah beli:** bilangan bulat dengan syarat jumlah $\ge 1$ cup.
- **Ketentuan diskon:** potongan **10%** dari subtotal apabila jumlah beli $\ge 3$ cup. Jika jumlah beli $< 3$ cup, diskon bernilai **0%**.
- **Rumus perhitungan:**

```python
subtotal = harga_per_cup * jumlah
diskon = int(subtotal * 0.10)  # jika jumlah >= 3
diskon = 0                     # jika jumlah < 3
total = subtotal - diskon
```

**Tabel contoh perhitungan acuan:**

| Menu Kopi | Jumlah | Subtotal | Diskon | Total Bayar |
| :--- | :--- | :--- | :--- | :--- |
| Americano | 2 cup | Rp30.000 | Rp0 | Rp30.000 |
| Latte | 1 cup | Rp20.000 | Rp0 | Rp20.000 |
| Americano | 4 cup | Rp60.000 | Rp6.000 | Rp54.000 |
| Latte | 3 cup | Rp60.000 | Rp6.000 | Rp54.000 |

## 3. Spesifikasi Fitur Program (4 Menu)

Ketika program pertama kali dijalankan, program wajib membaca data dari `pesanan.txt` ke dalam `list`. Apabila file belum ada, program tetap berjalan dengan `list` kosong tanpa mengalami *crash*. Setelah itu, tampilkan menu berikut secara berulang sampai pengguna memilih **Keluar**:

1. **Tambah Pesanan**
   - Meminta input nama pembeli, menu kopi (`Americano` atau `Latte`), dan jumlah beli dalam cup (bilangan bulat $\ge 1$).
   - Menghitung subtotal, diskon, dan total bayar menggunakan fungsi di `kopi.py`.
   - Membuat kode pesanan acak menggunakan modul `random` dengan format `KPI-XXX` (`XXX` berupa angka acak pada rentang `100` sampai `999` menggunakan `random.randint(100, 999)`).
   - Menampilkan ringkasan struk pesanan, menambahkan data ke dalam `list`, lalu langsung menyimpan data terbaru ke file `pesanan.txt`.
2. **Lihat Daftar Pesanan**
   - Jika `list` masih kosong, tampilkan pesan informasi melalui fungsi di `kopi.py` bahwa belum ada data pesanan.
   - Jika sudah ada data, tampilkan seluruh data bernomor mulai dari `1` menggunakan perulangan `for`. Tampilkan kode pesanan, nama pembeli, menu kopi, jumlah cup, dan total bayar untuk setiap data.
   - Di bagian akhir daftar, tampilkan hasil akumulasi berupa **jumlah pesanan** dan **total pendapatan** (penjumlahan seluruh total bayar).
3. **Undi Kopi Gratis**
   - Jika `list` masih kosong, tampilkan pesan bahwa belum ada peserta undian.
   - Jika tersedia data, pilih 1 data pesanan secara acak menggunakan `random.choice()`, lalu tampilkan kode pesanan dan nama pemenangnya. Voucher berlaku untuk gratis 1 cup pada transaksi berikutnya dan tidak mengubah data maupun pendapatan yang sudah tercatat.
4. **Keluar**
   - Menampilkan pesan penutup melalui fungsi di `kopi.py` dan menghentikan program dengan rapi.

## 4. Format File Penyimpanan & Penanganan Error

- **Format `pesanan.txt`** (satu data pesanan per baris, dipisahkan tanda `|`, sertakan `\n` saat menulis, dan bersihkan menggunakan `.strip()` saat membaca):

```text
KPI-714|Fajar|Latte|3|54000
KPI-302|Alya|Americano|2|30000
```

- **Penanganan error (`try-except`) wajib mencakup:**
  - `ValueError`: saat pengguna memasukkan teks/huruf pada pilihan menu atau jumlah beli.
  - `FileNotFoundError`: saat file `pesanan.txt` belum ditemukan ketika program mulai dijalankan.
- **Validasi kondisi wajib mencegah:**
  - Nama pembeli kosong (hanya menekan Enter atau spasi).
  - Menu kopi selain `Americano` atau `Latte` (input tidak peka huruf besar/kecil, misal `americano` atau `latte`, tetap disarankan diterima).
  - Jumlah beli $\le 0$.
