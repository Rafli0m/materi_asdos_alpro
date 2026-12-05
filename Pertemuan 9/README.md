# Pertemuan 9: Handling Error (Penanganan Error) untuk Pemula

Catatan dan kode materi praktikum **Algoritma & Pemrograman (ALPRO)** mengenai penanganan error (*Exception Handling*) di Python secara bertahap dari nol hingga studi kasus lengkap.

---

## Urutan Belajar Tahap Bertahap

1. [`01_try_except_dasar.py`](./01_try_except_dasar.py)  
   Mengenal kenapa program bisa *crash* dan cara mencegahnya dengan `try - except` paling dasar.
2. [`02_error_spesifik.py`](./02_error_spesifik.py)  
   Menangkap jenis error spesifik (`ValueError`, `ZeroDivisionError`, serta `Exception as e`).
3. [`03_else_dan_finally.py`](./03_else_dan_finally.py)  
   Memahami alur lengkap `try - except - else - finally`.
4. [`04_validasi_while_true.py`](./04_validasi_while_true.py)  
   Mengulang permintaan input dengan `while True` sampai valid serta menangani `KeyboardInterrupt`.
5. [`05_index_error_dan_raise.py`](./05_index_error_dan_raise.py)  
   Menangani `IndexError` pada `list` dan membuat error aturan logika sendiri dengan `raise ValueError(...)`.
6. [`06_studi_kasus_fungsi_menu.py`](./06_studi_kasus_fungsi_menu.py)  
   Menggabungkan fungsi (`def`), `list`, menu `while True`, dan error handling dalam aplikasi Kasir Kantin Aman.

---

## Ringkasan Jenis Error yang Sering Ditemui Pemula

| Nama Error | Penyebab Umum | Contoh |
| --- | --- | --- |
| `ValueError` | Nilai/format salah saat konversi atau validasi | `int("abc")` |
| `ZeroDivisionError` | Membagi angka dengan nol | `10 / 0` |
| `IndexError` | Mengakses indeks `list` di luar batas | `data[10]` pada list berisi 3 item |
| `KeyboardInterrupt` | Pengguna menghentikan program dengan `Ctrl+C` | Interupsi keyboard di terminal |

---

## 3 Soal Latihan & Penyelesaiannya

Lihat deskripsi soal dan pembahasannya di [`soal/SOAL_DAN_PEMBAHASAN.md`](./soal/SOAL_DAN_PEMBAHASAN.md):

1. **Soal 1:** [`soal/soal_01.py`](./soal/soal_01.py) — Kalkulator Pembagian Dua Angka (`while True`, `ValueError`, `ZeroDivisionError`, `else`).
2. **Soal 2:** [`soal/soal_02.py`](./soal/soal_02.py) — Pencarian Buku Perpustakaan Berdasarkan Nomor Urut (`list`, percabangan `< 1`, `ValueError`, `IndexError`, `finally`).
3. **Soal 3:** [`soal/soal_03.py`](./soal/soal_03.py) — Rekap & Rata-Rata Nilai Tugas Mahasiswa (`list`, validasi rentang `0-100`, `ValueError`, `ZeroDivisionError`, `finally`).

---

## Cara Menjalankan

Pastikan Python 3 sudah terpasang, lalu jalankan file dari folder `Pert 9_ catatan`:

```bash
python 01_try_except_dasar.py
python 02_error_spesifik.py
python 03_else_dan_finally.py
python 04_validasi_while_true.py
python 05_index_error_dan_raise.py
python 06_studi_kasus_fungsi_menu.py

python soal/soal_01.py
python soal/soal_02.py
python soal/soal_03.py
```
