# ==========================================
# Modul: pesan.py
# Berisi fungsi untuk menampilkan hasil rekap nilai
# ==========================================

def cetak_hasil(nama, nilai_akhir, predikat):
    """Menampilkan nama, nilai akhir (2 desimal), dan predikat mahasiswa."""
    print("\nHasil Rekap Nilai")
    print(f"Nama mahasiswa: {nama}")
    print(f"Nilai akhir: {nilai_akhir:.2f}")
    print(f"Predikat: {predikat}")
