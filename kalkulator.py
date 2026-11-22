# Input
angka1 = int(input("Angka 1: "))
angka2 = int(input("Angka 2: "))

# Proses
tambah = angka1 + angka2
kurang = angka1 - angka2
kali = angka1 * angka2
bagi = angka1 / angka2
bagi_bulat = angka1 // angka2
sisa_bagi = angka1 % angka2
pangkat = angka1 ** angka2

# Output
print(f"{angka1} + {angka2} = {tambah}")
print(f"{angka1} - {angka2} = {kurang}")
print(f"{angka1} * {angka2} = {kali}")
print(f"{angka1} / {angka2} = {bagi}")
print(f"{angka1} // {angka2} = {bagi_bulat}")
print(f"{angka1} % {angka2} = {sisa_bagi}")
print(f"{angka1} ** {angka2} = {pangkat}")
