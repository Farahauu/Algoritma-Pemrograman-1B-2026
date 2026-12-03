print("=== PROGRAM PEMERIKSAAN LAMPU TAMAN KOTA ===")

jumlah_baris = int(input("Masukkan jumlah baris lampu: "))
jumlah_lampu_per_baris = int(input("Masukkan jumlah lampu pada setiap baris: "))

for baris in range(1, jumlah_baris + 1):
  print(f"\n--- Memeriksa Baris ke-{baris} ---")
  for lampu in range(1, jumlah_lampu_per_baris + 1):
    if lampu % 3 == 0:
      print(f"Lampu nomor {lampu}: Mengalami gangguan")
    else:
      print(f"Lampu nomor {lampu}: Berfungsi normal")

print(
    "\nSeluruh lampu pada baris terakhir telah diperiksa. Silakan periksa"
    " sumber listrik utama taman.")