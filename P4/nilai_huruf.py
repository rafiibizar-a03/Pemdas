nilai = float(input("Masukkan nilai: "))

if nilai < 0 or nilai > 100:
    print("Nilai tidak valid")
elif nilai >= 85:
    print("Grade A")
elif nilai >= 75:
    print("Grade B")
elif nilai >= 60:
    print("Grade C")
elif nilai >= 50:
    print("Grade D")
else:
    print("Grade E")
