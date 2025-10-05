# Program Penjumlahan dan Pengecekan Umur

# Input nama dan umur
nama = input("Masukkan nama Anda: ")
umur = int(input("Masukkan umur Anda: "))

# Input dua bilangan untuk dijumlahkan
bil1 = float(input("Masukkan bilangan pertama: "))
bil2 = float(input("Masukkan bilangan kedua: "))

# Proses penjumlahan
hasil = bil1 + bil2

# Tampilkan hasil penjumlahan
print("\nHalo,", nama)
print("Hasil penjumlahan", bil1, "+", bil2, "=", hasil)

# Cek apakah sudah cukup umur
if umur >= 18:
    print("Anda sudah cukup umur (>=18 tahun).")
else:
    print("Anda belum cukup umur (<18 tahun).")
