print("=== PROGRAM PENGOLAHAN NILAI MAHASISWA ===")
jumlah_mhs = 10
data_mahasiswa = []

# Variabel statistik
kategori_count = {"A": 0, "B": 0, "C": 0, "D": 0, "E": 0}
total_nilai_akhir = 0
nilai_tertinggi = -1
nama_tertinggi = ""
nilai_terendah = 101
nama_terendah = ""

for i in range(1, jumlah_mhs + 1):
  print(f"\nData Mahasiswa ke-{i}")
  nama = input("Nama: ")
  tugas = float(input("Nilai Tugas (0-100): "))
  uts = float(input("Nilai UTS (0-100): "))
  uas = float(input("Nilai UAS (0-100): "))

  # Hitung nilai akhir
  nilai_akhir = (0.3 * tugas) + (0.3 * uts) + (0.4 * uas)

  # Tentukan kategori
  if nilai_akhir >= 85:
    kategori = "A"
  elif nilai_akhir >= 75:
    kategori = "B"
  elif nilai_akhir >= 65:
    kategori = "C"
  elif nilai_akhir >= 50:
    kategori = "D"
  else:
    kategori = "E"

  kategori_count[kategori] += 1
  total_nilai_akhir += nilai_akhir

  if nilai_akhir > nilai_tertinggi:
    nilai_tertinggi = nilai_akhir
    nama_tertinggi = nama

  if nilai_akhir < nilai_terendah:
    nilai_terendah = nilai_akhir
    nama_terendah = nama

  data_mahasiswa.append({
      "nama": nama,
      "tugas": tugas,
      "uts": uts,
      "uas": uas,
      "akhir": nilai_akhir,
      "kategori": kategori,
  })

# Tampilkan Daftar Nilai (Perbaikan ada pada bagian f-string format :<12)
print(
    "\n"
    + "=" * 70
    + "\nNO\tNAMA\t\tTUGAS\tUTS\tUAS\tN.AKHIR\tKAT\n"
    + "=" * 70
)
for idx, m in enumerate(data_mahasiswa, 1):
  print(
      f"{idx}\t{m['nama']:<12}\t{m['tugas']}\t{m['uts']}\t{m['uas']}\t{m['akhir']:.2f}\t{m['kategori']}"
  )
print("=" * 70)

# Tampilkan Statistik Akhir
print("\n=== STATISTIK KELAS ===")
print("Jumlah Mahasiswa per Kategori:")
for kat, jml in kategori_count.items():
  print(f"- Kategori {kat}: {jml} orang")

rata_rata_kelas = total_nilai_akhir / jumlah_mhs
print(
    f"\nNilai Akhir Tertinggi : {nilai_tertinggi:.2f} ({nama_tertinggi})"
)
print(f"Nilai Akhir Terendah  : {nilai_terendah:.2f} ({nama_terendah})")
print(f"Rata-rata Kelas       : {rata_rata_kelas:.2f}")