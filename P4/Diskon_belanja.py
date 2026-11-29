total_belanja = float(input("Masukkan total belanja: "))

if total_belanja >= 500000:
    diskon = 0.20
elif total_belanja >= 250000:
    diskon = 0.10
else:
    diskon = 0

potongan = total_belanja * diskon
total_bayar = total_belanja - potongan

print("Total belanja:", total_belanja)
print("Diskon:", potongan)
print("Total bayar:", total_bayar)
