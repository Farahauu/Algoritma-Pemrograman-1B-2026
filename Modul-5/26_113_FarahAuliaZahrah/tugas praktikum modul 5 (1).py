def hitung_pelanggan(n):
    # Basis rekursi: hari ke-1 dan ke-2 jumlahnya 1
    if n == 1 or n == 2:
        return 1
    # Langkah rekursif 
    else:
        return hitung_pelanggan(n - 1) + hitung_pelanggan(n - 2)
    
# Program utama (Dinamis)
try:
    hari = int(input("Masukkan hari ke-N: "))
    if hari < 1:
        print("Hari harus berupa bilangan bulat positif!")
    else:
        jumlah = hitung_pelanggan(hari)
        print(f"Jumlah pelanggan pada hari ke-{hari} adalah: {jumlah} orang")
except ValueError:
    print("Mohon masukkan angka yang valid!")