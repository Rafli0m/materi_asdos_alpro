# ==========================================
# Modul: bmi.py
# Berisi fungsi perhitungan dan kategori BMI
# ==========================================

def hitung_bmi(berat, tinggi_cm):
    """Menghitung nilai BMI dari berat (kg) dan tinggi (cm)."""
    tinggi_m = tinggi_cm / 100
    return berat / (tinggi_m ** 2)


def tentukan_kategori(nilai_bmi):
    """Menentukan kategori berat badan berdasarkan nilai BMI."""
    if nilai_bmi >= 30.0:
        return "Obesitas"
    elif nilai_bmi >= 25.0:
        return "Kelebihan Berat Badan"
    elif nilai_bmi >= 18.5:
        return "Normal"
    else:
        return "Kurus"
