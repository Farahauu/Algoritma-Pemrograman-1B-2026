print("=== PROGRAM POLA DUA PIRAMIDA ANGKA BERHADAPAN ===")

n = int(input("Masukkan bilangan bulat positif (n): "))

for i in range(1, n + 1):
  # Piramida pertama (kiri) - angka menaik dari 1 ke i
  pola1 = ""
  for j in range(1, i + 1):
    pola1 += str(j) + " "

  # Spasi pemisah antarpola (semakin ke bawah semakin mengecil)
  spasi = " " * (4 * (n - i))

  # Piramida kedua (kanan/cerminan) - angka menurun dari i ke 1
  pola2 = ""
  for j in range(i, 0, -1):
    pola2 += str(j) + " "

  # Cetak gabungan kedua piramida
  print(pola1 + spasi + pola2)