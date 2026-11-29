jenis = input("Jenis kendaraan (motor/mobil): ")
jam = int(input("Lama parkir (jam): "))

if jenis == "motor":
    tarif = 2000
elif jenis == "mobil":
    tarif = 5000
else:
    tarif = 0
    print("Jenis kendaraan tidak dikenal")

biaya = tarif * jam

if biaya > 20000:
    biaya = 20000

print(f"Biaya parkir: Rp{biaya}")
