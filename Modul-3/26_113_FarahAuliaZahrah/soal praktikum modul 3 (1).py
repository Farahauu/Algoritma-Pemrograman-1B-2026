print("=== PROGRAM TARIF BUS SIDOARJO ===")
jumlah_penumpang = 0
total_pendapatan = 0
total_jarak = 0
jarak_terjauh = 0

while True:
  jarak = float(input("Masukkan jarak tempuh penumpang (km) [0 untuk berhenti]: "))

  if jarak == 0:
    break
  elif jarak < 0:
    print("Jarak tidak valid! Masukkan angka positif.")
    continue

  # Hitung tarif dasar berdasarkan ketentuan jarak
  if jarak <= 5:
    tarif = 3000
  elif jarak <= 15:
    tarif = 3000 + (jarak - 5) * 1000
  else:
    tarif = 13000 + (jarak - 15) * 500

  jumlah_penumpang += 1

  # Diskon 50% untuk penumpang ke-5, ke-10, dst.
  if jumlah_penumpang % 5 == 0:
    tarif = tarif * 0.5
    print(
        f"Selamat! Penumpang ke-{jumlah_penumpang} mendapat diskon 50%. Tarif"
        f" menjadi: Rp {tarif:,.0f}"
    )
  else:
    print(f"Tarif penumpang: Rp {tarif:,.0f}")

  total_pendapatan += tarif
  total_jarak += jarak

  if jarak > jarak_terjauh:
    jarak_terjauh = jarak

# Tampilkan hasil akhir
print("\n=== REKAPITULASI AKHIR ===")
if jumlah_penumpang > 0:
  rata_rata_jarak = total_jarak / jumlah_penumpang
  print(f"Jumlah Total Penumpang : {jumlah_penumpang}")
  print(f"Total Pendapatan       : Rp {total_pendapatan:,.0f}")
  print(f"Jarak Terjauh          : {jarak_terjauh} km")
  print(f"Rata-rata Jarak        : {rata_rata_jarak:.2f} km")
else:
  print("Tidak ada data penumpang yang diproses.")