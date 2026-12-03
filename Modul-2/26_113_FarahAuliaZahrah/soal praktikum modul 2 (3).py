suhu = float(input("Masukkan suhu reaktor (Celcius): "))
tekanan = float(input("Maskkan tekanan gas (Bar): "))

print(f"Suhu: {suhu}oC , Tekanan: {tekanan} Bar")

if suhu > 1000:
    if tekanan > 50:
        statusbahaya = "MELTDOWN! SEGERA EVAKUASI!"
    else:
        statusbahaya = "Bahaya suhu: Segera Turunkan daya!"
elif suhu > 500:
    if tekanan > 30:
        statusbahaya = "Tekanan tidak stabil"
    else: statusbahaya = "Operasi reaktor normal"
else:
    statusbahaya = "Reaktor belum cukup panas"

print(f"Pesan status bahaya reaktor: {statusbahaya}")

statuspompa = "Pompa maksimal air" if suhu > 800 else "Pompa normal"
print(f"Status pompa air: {statuspompa}")