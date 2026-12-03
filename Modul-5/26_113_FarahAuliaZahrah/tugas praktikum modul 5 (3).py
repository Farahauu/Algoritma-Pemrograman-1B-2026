def hitung_nilai_mahasiswa(nama, tugas, uts, uas):
    # Menghitung nilai akhir berdasarkan bobot
    nilai_akhir = (0.3 * tugas) + (0.3 * uts) + (0.4 * uas)
    
    # Menentukan grade dan status kelulusan
    if nilai_akhir >= 85:
        grade = "A"
        status = "Lulus"
    elif nilai_akhir >= 70:
        grade = "B"
        status = "Lulus"
    elif nilai_akhir >= 55:
        grade = "C"
        status = "Lulus"
    else:
        grade = "D"
        status = "Tidak Lulus"
        
    # Menampilkan hasil perhitungan secara lengkap
    print("\n" + "="*35)
    print("    HASIL AKHIR PENILAIAN MAHASISWA")
    print("="*35)
    print(f"Nama Mahasiswa : {nama}")
    print(f"Nilai Tugas    : {tugas}")
    print(f"Nilai UTS      : {uts}")
    print(f"Nilai UAS      : {uas}")
    print(f"Nilai Akhir    : {nilai_akhir:.2f}")
    print(f"Grade          : {grade}")
    print(f"Status         : {status}")
    print("="*35)

# Program Utama (Dinamis)
nama_mhs = input("Masukkan Nama Mahasiswa: ")
tugas_mhs = float(input("Masukkan Nilai Tugas (0-100): "))
uts_mhs = float(input("Masukkan Nilai UTS (0-100): "))
uas_mhs = float(input("Masukkan Nilai UAS (0-100): "))

# Memanggil fungsi
hitung_nilai_mahasiswa(nama_mhs, tugas_mhs, uts_mhs, uas_mhs)