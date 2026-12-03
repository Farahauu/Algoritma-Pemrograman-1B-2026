totalbelanja = float(input("Masukkan total belanja awal (Rp): "))

if totalbelanja % 100000 == 0:
    totalakhir = 0
elif totalbelanja % 50000 == 0:
    totalakhir = totalbelanja * 0.5
elif totalbelanja % 10000 == 0:
    totalakhir = totalbelanja * 0.8 
elif totalbelanja >= 200000:
    totalakhir = totalbelanja * 0.9
else:
    totalakhir = totalbelanja

print(f"Total belanja awal sebelum diskon: Rp {totalbelanja:,.0f}")
print(f"Total harga akhir yang harus dibayarkan: Rp {totalakhir:,.0f}")

statuspoin = "Poin Bertambah" if totalakhir > 0 else "Tidak ada poin"
print(f"Status Poin: {statuspoin}")
