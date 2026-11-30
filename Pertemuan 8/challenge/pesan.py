# ==========================================
# Modul: pesan.py
# Berisi fungsi tampilan hasil pengukuran BMI
# ==========================================

def cetak_hasil(nama, nilai_bmi, kategori):
    """Mencetak ringkasan hasil pengukuran BMI dengan rapi."""
    print("\n" + "=" * 41)
    print("        HASIL PENGUKURAN BMI")
    print("=" * 41)
    print(f"Nama Mahasiswa : {nama}")
    print(f"Nilai BMI      : {nilai_bmi:.2f}")
    print(f"Kategori       : {kategori}")
    print("=" * 41)
