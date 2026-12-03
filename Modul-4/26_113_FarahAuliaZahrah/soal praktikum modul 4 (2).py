print("=== PROGRAM PENGHITUNGAN GAJI MINGGUAN KARYAWAN (VERSI UPDATE) ===")

total_gaji = 0
gaji_pokok_harian = 100000
tambahan_shift_malam = 50000

for hari in range(1, 8):
  print(f"\n--- Hari ke-{hari} ---")

  # Validasi jam lembur sesuai ketentuan baru dari Asprack:
  # Hanya 1, 2, 3, 4, 6, dan 8 jam yang valid.
  # 5, 7, di atas 8, atau angka negatif dianggap tidak sesuai ketentuan.
  while True:
    jam_lembur = int(
        input(
            "Masukkan jam lembur (Valid: 1, 2, 3, 4, 6, 8 jam): "
      )
    )
    
    if jam_lembur in [1, 2, 3, 4, 6, 8]:
      break  # Keluar dari loop jika jam lembur valid
    elif jam_lembur == 0:
      break  # Jika tidak lembur (0 jam), valid
    else:
      print(
          "Peringatan: Jumlah lembur tidak sesuai ketentuan "
          "(5 jam, 7 jam, atau >8 jam tidak dapat dihitung/melebihi batas). "
          "Silakan masukkan ulang."
      )

  # Menentukan upah lembur berdasarkan ketentuan yang valid
  upah_lembur = 0
  if 1 <= jam_lembur <= 3:
    upah_lembur = jam_lembur * 25000
  elif jam_lembur == 4:
    upah_lembur = 100000
  elif jam_lembur == 6:
    upah_lembur = 200000
  elif jam_lembur == 8:
    upah_lembur = 300000
  else:
    upah_lembur = 0  # Untuk 0 jam lembur

  # Input status shift malam
  shift_malam = (
      input("Apakah bekerja pada shift malam di hari ini? (y/t): ")
      .strip()
      .lower()
  )
  bonus_shift = tambahan_shift_malam if shift_malam == "y" else 0

  # Perhitungan gaji harian
  gaji_harian = gaji_pokok_harian + upah_lembur + bonus_shift
  total_gaji += gaji_harian

  print(
      f"Gaji hari ke-{hari}: Rp{gaji_harian:,} (Pokok: Rp{gaji_pokok_harian:,}"
      f" + Lembur: Rp{upah_lembur:,} + Shift Malam: Rp{bonus_shift:,})"
  )

print("\n" + "=" * 45)
print(f"Total Gaji Mingguan Karyawan (7 Hari): Rp{total_gaji:,}")
print("=" * 45)