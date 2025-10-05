# Program Menghitung Luas dan Keliling Persegi Panjang

# Input panjang dan lebar (tipe data float supaya bisa desimal)

panjang = float(input("Masukkan panjang persegi panjang: "))
lebar = float(input("Masukkan lebar persegi panjang: "))

# Hitung luas (operator perkalian *)
luas = panjang * lebar

# Hitung keliling (operator penjumlahan + dan perkalian *)
keliling = 2 * (panjang + lebar)

# Tampilkan hasil
print("\n=== Hasil Perhitungan ===")
print("Panjang:", panjang)
print("Lebar  :", lebar)
print("Luas   =", luas)
print("Keliling =", keliling)