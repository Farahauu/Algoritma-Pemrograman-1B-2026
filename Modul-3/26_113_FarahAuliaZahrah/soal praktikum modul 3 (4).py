print("=== PROGRAM SELEKSI BEASISWA MAHASISWA ===")
kuota_penuh = 3
jumlah_beasiswa_penuh = 0

for i in range(1, 11):
  print(f"\n--- Seleksi Mahasiswa ke-{i} dari 10 ---")
  nama = input("Masukkan Nama Mahasiswa: ")
  ipk = float(input("Masukkan IPK: "))

  # Jika IPK kurang dari 3.00, lewati (tidak memenuhi syarat)
  if ipk < 3.00:
    print(
        f"Status: {nama} TIDAK LULUS (IPK < 3.00). Melewati ke mahasiswa"
        " berikutnya."
    )
    continue

  penghasilan = float(
      input("Masukkan Penghasilan Orang Tua per Bulan (Rp): ")
  )

  # Cek ketentuan beasiswa berdasarkan penghasilan
  if penghasilan <= 3000000:
    status_beasiswa = "Beasiswa Penuh"
    jumlah_beasiswa_penuh += 1
  elif penghasilan <= 5000000:
    status_beasiswa = "Beasiswa Sebagian"
  else:
    status_beasiswa = "Tidak Mendapat Beasiswa"

  print(f"Hasil Seleksi {nama}: {status_beasiswa}")

  # Jika kuota beasiswa penuh sudah mencapai 3, hentikan proses perulangan
  if jumlah_beasiswa_penuh >= kuota_penuh:
    print(
        "\n[INFO] Kuota beasiswa penuh (3 mahasiswa) telah terpenuhi. Proses"
        " seleksi dihentikan!"
    )
    break

print("\n=== PROGRAM SELEKSI SELESAI ===")