# ==============================================================================
# PRAKTIKUM ALGORITMA DAN PEMROGRAMAN - PERTEMUAN 9
# TAHAP 2: Menangkap Jenis Error Spesifik (ValueError & ZeroDivisionError)
# ==============================================================================

"""
PENJELASAN:
1. Menggunakan `except:` tanpa menyebutkan nama error sering menyulitkan kita
   memberi pesan yang tepat kepada pengguna karena semua error dianggap sama.
2. Praktik yang baik adalah menyebutkan jenis error secara spesifik:
   - `ValueError`        : Terjadi saat nilai/format input salah
                           (contoh: int("abc") atau float("xyz")).
   - `ZeroDivisionError` : Terjadi saat mencoba membagi angka dengan 0
                           (contoh: 10 / 0).
3. Kita boleh menulis lebih dari satu blok `except` untuk satu blok `try`.
4. `except Exception as e:` dapat dipakai di bagian paling bawah sebagai
   penangkap cadangan sekaligus melihat pesan error asli di variabel `e`.
"""

print("=== KALKULATOR PEMBAGIAN (TAHAP 2) ===")

try:
    # Meminta dua bilangan desimal/bulat dari pengguna
    angka_1 = float(input("Masukkan angka pembilang : "))
    angka_2 = float(input("Masukkan angka penyebut  : "))

    # Operasi pembagian yang berisiko ZeroDivisionError jika angka_2 == 0
    hasil = angka_1 / angka_2
    print(f"Hasil: {angka_1} / {angka_2} = {hasil}")

except ValueError:
    # Dijalankan khusus jika pengguna mengetik selain angka (misal: "halo")
    print("Error Input (ValueError): Anda harus memasukkan angka yang valid!")

except ZeroDivisionError:
    # Dijalankan khusus jika pengguna memasukkan 0 sebagai penyebut
    print("Error Matematika (ZeroDivisionError): Angka penyebut tidak boleh 0!")

except Exception as e:
    # Cadangan jika muncul error lain yang belum diperkirakan
    print(f"Terjadi error lain yang tidak terduga: {e}")

print("Proses perhitungan selesai.")
