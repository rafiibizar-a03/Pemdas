# Input
berat = float(input("Berat (kg): "))
tinggi = float(input("Tinggi (cm): "))

# Proses
bmi = berat / (tinggi / 100) ** 2

# Output
print(f"BMI kamu: {bmi:.2f}")
