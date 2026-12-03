def cek_palindrom(kata):
    # Mengubah kata menjadi huruf kecil dan menghilangkan spasi agar lebih akurat
    kata_bersih = kata.lower().replace(" ", "")
    # Membalik string menggunakan slicing [::-1]
    return kata_bersih == kata_bersih[::-1]

# Program utama (Dinamis)
input_kata = input("Masukkan sebuah kata untuk dicek: ")
hasil = cek_palindrom(input_kata)

print(f"Apakah kata '{input_kata}' merupakan palindrom? {hasil}")
