pin = int(input("Masukkan 3 digit PIN: "))
jam = int(input("Masukkan jam kedatangan (format 0-23): "))

digit1 = pin // 100
digit2 = (pin // 10) % 10
digit3 = pin % 10

print(f"digit 1: {digit1}, digit 2: {digit2}, digit 3: {digit3}")

if pin % 5 == 0:
    if jam < 12:
        statusakses = "garasi pagi terbuka"
    else:
        statusakses = "garasi malam terbuka, lampu dinyalakan"
elif pin % 2 == 0:
    if (digit1 + digit3) == digit2:
        statusakses = "garasi VIP terbuka khusus bos"
    else:
        statusakses = "kode genap ditolak, alarm berbunyi!"
else: 
    statusakses = "akses ditolak sepenuhnya"

print(f"pesan status akses pintu garasi: {statusakses}")

statuscctv = "mode malam merekam" if jam > 18 else "mode siang standby"
print(f"status kamera cctv: {statuscctv}")