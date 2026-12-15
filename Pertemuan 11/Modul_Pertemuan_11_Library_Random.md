# MODUL PRAKTIKUM ALGORITMA DAN PEMROGRAMAN
## Pertemuan 11: Penggunaan Library `random` pada Python

---

## A. Tujuan Pembelajaran

Setelah mempelajari modul ini, mahasiswa diharapkan mampu:
1. Memahami konsep pembangkitan nilai acak menggunakan library bawaan `random` pada Python.
2. Mengimpor library `random` dengan pernyataan `import random`.
3. Menggunakan fungsi `random.randint()` untuk menghasilkan bilangan bulat acak dalam rentang tertentu.
4. Menggunakan `random.choice()`, `random.sample()`, dan `random.shuffle()` untuk memilih serta mengacak elemen pada `list`.
5. Menggabungkan library `random` dengan fungsi (`def`), percabangan (`if-elif-else`), perulangan (`while`/`for`), dan validasi input (`try-except`).
6. Membangun program interaktif berbasis menu yang memanfaatkan nilai acak.

---

## B. Dasar Teori

### 1. Apa Itu Library `random`?
Library `random` adalah modul bawaan (*standard library*) Python yang menyediakan berbagai fungsi untuk menghasilkan nilai acak, seperti bilangan acak, memilih elemen acak dari sebuah `list`, maupun mengacak urutan elemen di dalam `list`.

Karena sudah terpasang bersama Python, kita tidak perlu menginstal paket tambahan apa pun. Cukup tambahkan perintah `import random` di bagian atas program:

```python
import random
```

### 2. Fungsi-Fungsi Utama Library `random`

| Fungsi | Kegunaan | Contoh Pemanggilan | Contoh Hasil |
| :--- | :--- | :--- | :--- |
| `random.randint(a, b)` | Menghasilkan bilangan bulat (`int`) acak dari `a` sampai `b` (batas `a` dan `b` **ikut**). | `random.randint(1, 6)` | `4` |
| `random.choice(data)` | Memilih **1 elemen** secara acak dari `list` atau `string`. | `random.choice(["Budi", "Siti", "Andi"])` | `"Siti"` |
| `random.sample(data, k)` | Memilih **`k` elemen** secara acak **tanpa duplikat** (unik). | `random.sample(["Budi", "Siti", "Andi"], 2)` | `['Andi', 'Budi']` |
| `random.shuffle(list_data)` | Mengacak urutan elemen `list` secara langsung (*in-place*). | `random.shuffle(daftar_nama)` | Urutan `daftar_nama` berubah |
| `random.random()` | Menghasilkan bilangan desimal (`float`) acak `0.0 <= x < 1.0`. | `random.random()` | `0.6382...` |
| `random.uniform(a, b)` | Menghasilkan bilangan desimal (`float`) acak antara `a` dan `b`. | `random.uniform(24.0, 32.0)` | `28.45...` |
| `random.randrange(start, stop, step)` | Menghasilkan bilangan bulat acak seperti `range()` (batas `stop` **tidak** ikut). | `random.randrange(0, 11, 2)` | `6` |

### 3. Mengambil Elemen Acak dari `list`
Ada dua cara umum yang sering digunakan untuk mengambil 1 elemen secara acak dari sebuah `list`:

**Cara 1 — Menggunakan `random.choice()` (paling ringkas):**
```python
import random

daftar_nama = ["Budi", "Siti", "Andi", "Dewi", "Rizky"]
pemenang = random.choice(daftar_nama)
print(pemenang)
```

**Cara 2 — Menggunakan indeks acak dengan `random.randint()`:**
```python
import random

daftar_nama = ["Budi", "Siti", "Andi", "Dewi", "Rizky"]
indeks_acak = random.randint(0, len(daftar_nama) - 1)
pemenang = daftar_nama[indeks_acak]
print(pemenang)
```

### 4. Perbedaan `choice()`, `sample()`, dan `shuffle()`
- **`random.choice(data)`**: mengambil **1 elemen** saja.
- **`random.sample(data, k)`**: mengambil **`k` elemen berbeda** dalam bentuk `list` baru (tidak mengubah `list` asli). Nilai `k` tidak boleh melebihi `len(data)`.
- **`random.shuffle(data)`**: mengacak urutan elemen **`list` aslinya secara langsung** dan mengembalikan `None` (jangan ditampung dengan `hasil = random.shuffle(data)`).

---

## C. Praktik Terbimbing

### Contoh 1: Program Acak Dadu (`acak_dadu.py`)
Program ini mensimulasikan lemparan dadu 6 sisi menggunakan `random.randint(1, 6)` dengan pola menu berulang.

**Kode Program (`acak_dadu.py`):**
```python
"""Program simulasi lempar dadu menggunakan library bawaan random."""

# Mengimpor library random untuk menghasilkan angka mata dadu secara acak.
import random


def cetak_menu():
    # Tampilkan pilihan menu utama kepada pengguna.
    print("\nProgram Acak Dadu")
    print("1. Lempar dadu")
    print("2. Keluar")


def lempar_dadu():
    # random.randint(1, 6) menghasilkan bilangan bulat acak dari 1 sampai 6.
    hasil = random.randint(1, 6)
    return hasil


# Perulangan menu terus berjalan sampai pengguna memilih keluar.
while True:
    cetak_menu()
    menu = input("Pilih menu [1-2]: ")

    # Menu 1: memanggil fungsi lempar_dadu() dan menampilkan hasilnya.
    if menu == "1":
        angka_dadu = lempar_dadu()
        print(f"Hasil lemparan dadu: {angka_dadu}")

    # Menu 2: menghentikan perulangan untuk keluar dari program.
    elif menu == "2":
        print("Program selesai.")
        break

    # Tangani masukan selain pilihan menu yang tersedia.
    else:
        print("Pilihan tidak valid. Pilih menu 1 atau 2.")
```

---

### Contoh 2: Operasi `random` pada `list` (`undian_nama.py`)
Jika data tersimpan dalam `list` (misalnya daftar nama peserta), kita dapat memanfaatkan `random.choice()`, `random.sample()`, dan `random.shuffle()`.

**Potongan fungsi utama pada `undian_nama.py`:**
```python
daftar_nama = ["Budi", "Siti", "Andi", "Dewi", "Rizky"]


def pilih_satu_pemenang():
    # random.choice() memilih 1 elemen secara acak dari list.
    pemenang = random.choice(daftar_nama)
    print(f"Pemenang undian: {pemenang}")


def pilih_beberapa_pemenang():
    # Minta jumlah pemenang dan validasi agar berupa bilangan bulat.
    try:
        jumlah = int(input(f"Masukkan jumlah pemenang [1-{len(daftar_nama)}]: "))
    # ValueError muncul jika pengguna memasukkan selain bilangan bulat.
    except ValueError:
        print("Input harus berupa bilangan bulat.")
        return

    # Pastikan jumlah pemenang berada dalam rentang jumlah peserta yang tersedia.
    if jumlah < 1 or jumlah > len(daftar_nama):
        print(f"Masukkan angka antara 1 sampai {len(daftar_nama)}.")
        return

    # random.sample() memilih beberapa elemen acak tanpa ada nama yang sama.
    pemenang_list = random.sample(daftar_nama, jumlah)
    print("\nDaftar Pemenang Undian:")
    nomor = 1
    for nama in pemenang_list:
        print(f"{nomor}. {nama}")
        nomor = nomor + 1


def acak_urutan():
    # random.shuffle() mengacak urutan elemen list secara langsung.
    random.shuffle(daftar_nama)
    print("\nUrutan nama berhasil diacak:")
    tampilkan_nama()
```

Implementasi lengkap program menu undian & acak nama (lihat daftar, tambah nama, pilih 1 pemenang, pilih beberapa pemenang unik, dan acak urutan) tersedia pada file `undian_nama.py`.

---

## D. Contoh Pengerjaan Studi Kasus: Permainan Tebak Angka (`tebak_angka.py`)

### Deskripsi Soal
Buatlah program Python untuk permainan tebak angka menggunakan library bawaan `random` dengan ketentuan:
1. Tampilkan menu untuk mulai bermain atau keluar dari program.
2. Program dapat digunakan berulang kali sampai pengguna memilih keluar.
3. Buat fungsi `cetak_menu()` untuk menampilkan pilihan menu utama dan fungsi `mulai_permainan()` untuk menjalankan satu sesi permainan.
4. Komputer memilih 1 angka rahasia secara acak antara `1` sampai `100` menggunakan `random.randint(1, 100)`.
5. Pengguna terus menebak hingga benar dengan petunjuk `"Terlalu kecil"` atau `"Terlalu besar"`, serta mencatat jumlah percobaan yang valid.
6. Gunakan `try-except ValueError` untuk menangani input selain bilangan bulat dan validasi agar tebakan berada di rentang `1` sampai `100`.
7. Jika pilihan menu tidak tersedia, tampilkan pesan bahwa pilihan tidak valid.

### Penyelesaian (`tebak_angka.py`)
```python
"""Program permainan tebak angka menggunakan library bawaan random."""

# Mengimpor library random untuk menentukan angka rahasia secara acak.
import random


def cetak_menu():
    # Tampilkan pilihan menu utama kepada pengguna.
    print("\nProgram Tebak Angka")
    print("1. Mulai bermain")
    print("2. Keluar")


def mulai_permainan():
    # Menghasilkan satu angka rahasia acak antara 1 sampai 100.
    angka_rahasia = random.randint(1, 100)
    jumlah_percobaan = 0

    print("\nSaya sudah memilih angka antara 1 sampai 100. Coba tebak!")

    # Perulangan terus berjalan sampai tebakan pengguna benar.
    while True:
        try:
            # Konversi input teks menjadi bilangan bulat agar bisa dibandingkan.
            tebakan = int(input("Masukkan tebakanmu [1-100]: "))
        # ValueError muncul jika pengguna memasukkan selain bilangan bulat.
        except ValueError:
            print("Input harus berupa bilangan bulat.")
            continue

        # Pastikan angka tebakan berada dalam rentang 1 sampai 100.
        if tebakan < 1 or tebakan > 100:
            print("Masukkan angka antara 1 sampai 100.")
            continue

        # Tambah penghitung percobaan hanya untuk tebakan yang valid.
        jumlah_percobaan = jumlah_percobaan + 1

        # Bandingkan tebakan pengguna dengan angka rahasia dan beri petunjuk.
        if tebakan < angka_rahasia:
            print("Terlalu kecil! Coba angka yang lebih besar.")
        elif tebakan > angka_rahasia:
            print("Terlalu besar! Coba angka yang lebih kecil.")
        else:
            print(
                f"Selamat! Tebakanmu benar ({angka_rahasia}) "
                f"dalam {jumlah_percobaan} percobaan."
            )
            break


# Perulangan menu terus berjalan sampai pengguna memilih keluar.
while True:
    cetak_menu()
    menu = input("Pilih menu [1-2]: ")

    # Menu 1: memulai satu sesi permainan tebak angka baru.
    if menu == "1":
        mulai_permainan()

    # Menu 2: menghentikan perulangan untuk keluar dari program.
    elif menu == "2":
        print("Program selesai.")
        break

    # Tangani masukan selain pilihan menu yang tersedia.
    else:
        print("Pilihan tidak valid. Pilih menu 1 atau 2.")
```

### Contoh Keluaran Program
```text
Program Tebak Angka
1. Mulai bermain
2. Keluar
Pilih menu [1-2]: 1

Saya sudah memilih angka antara 1 sampai 100. Coba tebak!
Masukkan tebakanmu [1-100]: abc
Input harus berupa bilangan bulat.
Masukkan tebakanmu [1-100]: 150
Masukkan angka antara 1 sampai 100.
Masukkan tebakanmu [1-100]: 50
Terlalu kecil! Coba angka yang lebih besar.
Masukkan tebakanmu [1-100]: 75
Terlalu besar! Coba angka yang lebih kecil.
Masukkan tebakanmu [1-100]: 63
Selamat! Tebakanmu benar (63) dalam 3 percobaan.

Program Tebak Angka
1. Mulai bermain
2. Keluar
Pilih menu [1-2]: 2
Program selesai.
```

---

## E. Latihan Mandiri

### Latihan 1 — Program Tebak Lempar Koin (`soal/soal_01.txt`)
Buatlah program Python untuk permainan menebak hasil lempar koin melawan komputer menggunakan library `random`, dengan list `sisi_koin = ["gambar", "angka"]`:
- Tampilkan menu untuk mulai bermain atau keluar (berulang sampai pengguna memilih keluar).
- Buat fungsi `cetak_menu()` dan `cek_hasil(tebakan, hasil_koin)` yang mengembalikan `"Benar"` atau `"Salah"`.
- Saat bermain, minta input tebakan (`"gambar"` atau `"angka"`), tampilkan tebakan pemain, hasil koin, dan hasil akhirnya.
- Tangani input tebakan yang tidak valid dan pilihan menu yang tidak tersedia.

### Latihan 2 — Program Undian Doorprize Sederhana (`soal/soal_02.txt`)
Buatlah program Python untuk mengundi pemenang doorprize dari daftar peserta awal `["Budi", "Siti", "Andi", "Dewi", "Rizky"]`:
- Sediakan menu: lihat daftar peserta, tambah peserta baru, undi pemenang, dan keluar.
- Buat fungsi `cetak_menu()`, `tampilkan_peserta(daftar_peserta)`, dan `undi_pemenang(daftar_peserta)` yang mengembalikan satu nama terpilih secara acak.
- Tangani input nama kosong saat menambah peserta dan pilihan menu yang tidak tersedia.

### Latihan 3 — Program Kuis Penjumlahan Acak (`soal/soal_03.txt`)
Buatlah program Python untuk kuis penjumlahan dua bilangan bulat acak antara `1` sampai `20`:
- Sediakan menu untuk menjawab soal baru atau keluar (berulang sampai pengguna memilih keluar).
- Buat fungsi `cetak_menu()` dan `cek_jawaban(angka1, angka2, jawaban)` yang mengembalikan `"Benar"` atau `"Salah"`.
- Tampilkan hasil penilaian (serta jawaban yang benar jika jawaban pengguna salah).
- Gunakan `try-except ValueError` agar program tidak berhenti paksa jika pengguna memasukkan selain bilangan bulat.

---

## F. Kesalahan Umum (Common Pitfalls)

1. **Menamai file Python dengan nama `random.py`**
   - **Penyebab:** Python akan mengimpor file buatan sendiri tersebut, bukan library bawaan `random`, sehingga muncul `AttributeError` (misalnya `module 'random' has no attribute 'randint'`).
   - **Solusi:** Gunakan nama file lain seperti `acak_dadu.py`, `tebak_angka.py`, atau `latihan_random.py`.
2. **Menyimpan hasil `random.shuffle()` ke variabel baru**
   - **Penyebab:** `random.shuffle(daftar_nama)` mengacak list secara langsung (*in-place*) dan mengembalikan `None`. Menulis `hasil = random.shuffle(daftar_nama)` membuat `hasil` bernilai `None`.
   - **Solusi:** Panggil `random.shuffle(daftar_nama)` secara langsung tanpa penugasan ke variabel.
3. **Nilai `k` pada `random.sample(data, k)` melebihi jumlah elemen**
   - **Penyebab:** `random.sample()` memilih elemen unik tanpa duplikat, sehingga akan memicu `ValueError` jika `k > len(data)`.
   - **Solusi:** Pastikan selalu memvalidasi `1 <= k <= len(data)` sebelum memanggil `random.sample()`.
4. **Tertukar batas atas `random.randint()` dan `random.randrange()`**
   - **Penyebab:** `random.randint(1, 10)` dapat menghasilkan angka `10`, sedangkan `random.randrange(1, 10)` hanya menghasilkan angka `1` sampai `9`.
   - **Solusi:** Gunakan `random.randint(a, b)` jika batas atas `b` ingin ikut disertakan.
5. **Memanggil `random.choice()` pada `list` kosong**
   - **Penyebab:** Jika `list` tidak memiliki elemen sama sekali (`[]`), `random.choice()` akan memunculkan `IndexError`.
   - **Solusi:** Pastikan `list` berisi minimal satu elemen sebelum memanggil `random.choice()`.
