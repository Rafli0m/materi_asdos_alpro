# ==============================================================================
# PRAKTIKUM ALGORITMA DAN PEMROGRAMAN - PERTEMUAN 9
# TAHAP 5: Menangani IndexError pada List & Membuat Error Sendiri (raise)
# ==============================================================================

"""
PENJELASAN UNTUK MAHASISWA:
1. `IndexError`: Terjadi ketika kita mengakses elemen list pada indeks yang
   tidak ada (melebihi panjang list).
   Contoh: list berisi 3 item (indeks 0, 1, 2), lalu kita akses indeks 5.
2. `raise`: Digunakan untuk "melempar" atau memicu error secara sengaja ketika
   nilai yang dimasukkan pengguna melanggar aturan logika program kita.
   Contoh: `raise ValueError("Nomor tidak boleh negatif!")`
3. Mengapa perlu `raise`?
   Di Python, indeks negatif (seperti `-1`) secara default mengambil elemen
   paling belakang list. Dengan `raise ValueError`, kita bisa mencegah input
   nomor <= 0 agar tidak salah mengambil data terakhir.
"""

daftar_bahasa = ["Python", "C++", "Java", "JavaScript"]


def ambil_bahasa_berdasarkan_nomor(nomor_urut):
    """Mengambil nama bahasa pemrograman berdasarkan nomor urut mulai dari 1."""
    # Validasi logika dengan raise agar nomor 0 atau negatif langsung ditolak
    if nomor_urut <= 0:
        raise ValueError("Nomor urut harus dimulai dari 1 atau lebih!")

    # Mengubah nomor urut (mulai 1) menjadi indeks list (mulai 0)
    indeks = nomor_urut - 1

    # Jika indeks melebihi panjang list, baris ini otomatis memicu IndexError
    return daftar_bahasa[indeks]


print("=== PILIH BAHASA PEMROGRAMAN (TAHAP 5) ===")
for i, nama in enumerate(daftar_bahasa, start=1):
    print(f"{i}. {nama}")

try:
    pilihan = int(input("\nMasukkan nomor bahasa yang dipilih: "))
    hasil = ambil_bahasa_berdasarkan_nomor(pilihan)

except ValueError as pesan_error:
    # Menangkap ValueError dari int() MAUPUN dari `raise ValueError(...)`
    print(f"Input salah (ValueError): {pesan_error}")

except IndexError:
    # Menangkap IndexError jika nomor melebihi jumlah item dalam list
    print(f"Nomor tidak tersedia! Pilih angka 1 sampai {len(daftar_bahasa)}.")

else:
    print(f"Anda memilih bahasa: {hasil}")
