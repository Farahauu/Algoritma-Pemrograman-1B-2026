print("=== PROGRAM MENARA LAMPU HIAS ===")
while True:
  n = int(input("Masukkan tinggi setengah menara (2 - 30): "))
  if 2 <= n <= 30:
    break
  print("Rentang tidak valid! Harap masukkan angka antara 2 sampai 30.")

print("\n--- Hasil Menara Lampu Hias ---")
# Bagian Atas & Tengah (Membesar hingga baris ke-n)
for i in range(1, n + 1):
  baris = ""
  # Membuat deret angka naik lalu turun
  for j in list(range(1, i + 1)) + list(range(i - 1, 0, -1)):
    baris += str(
        j % 10
    )  # Mengambil digit terakhir jika > 9 (misal 10 jadi 0)
  # Cetak rata tengah
  print(baris.center(n * 2 - 1))

# Bagian Bawah (Mengecil dari n-1 ke 1)
for i in range(n - 1, 0, -1):
  baris = ""
  for j in list(range(1, i + 1)) + list(range(i - 1, 0, -1)):
    baris += str(j % 10)
  print(baris.center(n * 2 - 1))