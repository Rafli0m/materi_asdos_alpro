# ==============================================================================
# PRAKTIKUM ALGORITMA DAN PEMROGRAMAN - PERTEMUAN 9
# TAHAP 4: Validasi Input Berulang dengan while True & KeyboardInterrupt
# ==============================================================================

"""
PENJELASAN UNTUK MAHASISWA:
1. Pada tahap sebelumnya, jika pengguna salah input, program langsung selesai.
2. Agar lebih ramah pengguna, kita bisa menggabungkan `while True` dengan
   `try - except` sehingga program meminta input ulang sampai benar!
3. Jika input valid dan memenuhi syarat (misal 1 sampai 100), barulah kita
   keluar dari perulangan menggunakan `break`.
4. Kita juga bisa menangani `KeyboardInterrupt`, yaitu error yang muncul saat
   pengguna menekan Ctrl+C untuk menghentikan program secara paksa.
"""

print("=== VALIDASI INPUT BERULANG (TAHAP 4) ===")

while True:
    try:
        umur = int(input("Masukkan umur Anda (1 - 120): "))

        # Validasi aturan logika: angka harus di rentang 1 sampai 120
        if umur < 1 or umur > 120:
            print("Umur harus di antara 1 sampai 120. Silakan coba lagi.\n")
            continue

    except ValueError:
        # Jika pengguna mengetik huruf/simbol, loop tidak berhenti melainkan mengulang
        print("Input tidak valid! Harap masukkan angka bulat.\n")

    except KeyboardInterrupt:
        # Menangani jika pengguna menekan Ctrl+C di terminal
        print("\nProgram dihentikan oleh pengguna.")
        break

    else:
        # Blok else hanya jalan jika input berupa int DAN lolos pengecekan if di atas
        print(f"Terima kasih! Umur Anda ({umur} tahun) berhasil disimpan.")
        break
