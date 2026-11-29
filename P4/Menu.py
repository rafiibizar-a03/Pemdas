
print("=== MENU KALKULATOR ===")
print("1. Penjumlahan")
print("2. Pengurangan")
print("3. Perkalian")
print("4. Pembagian")

pilihan = int(input("Pilih menu (1-4): "))
angka1 = float(input("Masukkan angka pertama: "))
angka2 = float(input("Masukkan angka kedua: "))

match pilihan:
    case 1:
        hasil = angka1 + angka2
        print("Hasil penjumlahan:", hasil)
    case 2:
        hasil = angka1 - angka2
        print("Hasil pengurangan:", hasil)
    case 3:
        hasil = angka1 * angka2
        print("Hasil perkalian:", hasil)
    case 4:
        if angka2 == 0:
            print("Error: tidak bisa membagi dengan nol")
        else:
            hasil = angka1 / angka2
            print("Hasil pembagian:", hasil)
    case _:
        print("Pilihan menu tidak valid")
