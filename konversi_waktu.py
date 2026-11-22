# Input
total_detik = int(input("Jumlah detik: "))

# Proses
jam = total_detik // 3600
sisa_detik = total_detik % 3600
menit = sisa_detik // 60
detik = sisa_detik % 60

# Output
print(f"{jam} jam {menit} menit {detik} detik")
