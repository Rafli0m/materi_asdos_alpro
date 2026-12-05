# ==============================================================================
# PRAKTIKUM ALGORITMA DAN PEMROGRAMAN - PERTEMUAN 9
# TAHAP 3: Blok Lengkap try - except - else - finally
# ==============================================================================

"""
PENJELASAN:
Struktur lengkap penanganan error di Python terdiri dari 4 bagian:
1. `try`     : Blok berisi kode yang berpotensi menimbulkan error.
2. `except`  : Blok yang HANYA berjalan jika terjadi error di `try`.
3. `else`    : Blok yang HANYA berjalan jika `try` SUKSES tanpa error.
               (Cocok untuk memisahkan kode lanjutan agar blok `try` tetap ringkas).
4. `finally` : Blok yang SELALU berjalan di akhir, baik terjadi error maupun tidak.
               (Cocok untuk pesan penutup atau merapikan proses).
"""

print("=== PROGRAM KONVERSI NILAI UJIAN (TAHAP 3) ===")

try:
    # Hanya taruh baris yang paling rawan error di dalam try
    nilai = int(input("Masukkan nilai ujian (0 - 100): "))

except ValueError:
    # Jalan HANYA jika input bukan bilangan bulat
    print("Gagal! Input nilai harus berupa bilangan bulat.")

else:
    # Jalan HANYA jika try di atas berhasil tanpa ValueError
    print(f"Input valid! Nilai yang terbaca adalah {nilai}.")

    if nilai >= 75:
        print("Status: LULUS")
    elif nilai >= 0:
        print("Status: BELUM LULUS")
    else:
        print("Catatan: Nilai negatif tidak wajar untuk ujian.")

finally:
    # Selalu dijalankan apa pun hasil proses di atas (sukses ataupun error)
    print("------------------------------------------")
    print("Blok finally dijalankan: Proses pengecekan selesai.")
