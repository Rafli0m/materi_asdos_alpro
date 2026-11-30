# ==========================================
# Modul: nilai.py
# Berisi fungsi perhitungan dan predikat nilai
# ==========================================

def hitung_nilai_akhir(nilai_tugas, nilai_uts, nilai_uas):
    """Menghitung rata-rata dari nilai tugas, UTS, dan UAS."""
    return (nilai_tugas + nilai_uts + nilai_uas) / 3


def tentukan_predikat(nilai_akhir):
    """Menentukan predikat berdasarkan nilai akhir."""
    if nilai_akhir >= 81:
        return "A"
    elif nilai_akhir >= 61:
        return "B"
    elif nilai_akhir >= 41:
        return "C"
    else:
        return "D"
