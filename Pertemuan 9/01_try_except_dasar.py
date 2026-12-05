# ==============================================================================
# PRAKTIKUM ALGORITMA DAN PEMROGRAMAN - PERTEMUAN 9
# TAHAP 1: Kenapa Butuh Handling Error & Pengenalan try - except
# ==============================================================================

"""
PENJELASAN:
1. Saat program berjalan, error bisa terjadi ketika pengguna salah memasukkan data
   (misalnya diminta angka, tapi mengetik huruf).
2. Jika tidak ditangani, program akan langsung BERHENTI PAKSA (crash) dan
   memunculkan pesan error berwarna merah (Traceback).
3. Blok `try` dan `except` digunakan untuk "mencoba" menjalankan kode yang
   rawan error, lalu "menangkap" error tersebut agar program tetap berjalan rapi.

POLA DASAR:
    try:
        # Kode yang berpotensi menyebabkan error
    except:
        # Kode yang dijalankan jika terjadi error
"""
