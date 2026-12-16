# Operasi dan manipulasi string

# 1. Menyambung string (concatemate)
nama_pertama = "Deyrn"
nama_tengah = "D"
nama_akhir = "Targaryen"

nama_lengkap = nama_pertama + " " + nama_tengah + ". " + nama_akhir
print(nama_lengkap)

# 2. Menghitung panjang string [len]
panjang = len(nama_lengkap)
print("panjang dari " + nama_lengkap + " =", str(panjang), "karakter")

# 3. Operator untuk string

# untuk mengecek apakah ada komponen char di dalam string [in / not in]
d = "d"
status = d in nama_lengkap
print("string " + d + " ada di " + nama_lengkap + " =", str(status))

D = "D"
status = D in nama_lengkap
print("string " + D + " ada di " + nama_lengkap + " =", str(status))

d = "d"
status = d not in nama_lengkap
print("string " + d + " tidak ada di " + nama_lengkap + " =", str(status))

# mengulang string
print("wk"*5)
print(3*"wk")

# indexing adalah cara mengambil karakter tertentu di dalam string [[(nominal)]]
# nominal dikiri barawal dari 0
print("index ke-0 : ", nama_lengkap[0])
print("index ke-6 : ", nama_lengkap[6])
print("index ke-9 : ", nama_lengkap[9])

# Angka minus akan mengambil huruf dari kanan
print("index ke-(-1) : ", nama_lengkap[-1])
print("index ke-(-2) : ", nama_lengkap[-2])

# Mengindex secara range

"""angka dimulai dari 0 namun tambahkan satu angka untuk total skala)
seperti DEYRN[0-5] dan bukan DEYRN[0-4]"""

print("index ke-[0:3] : ", nama_lengkap[0:5])
print("index ke-[6:17] : ", nama_lengkap[6:18])
print("index ke-[0,2,4,6,8,10] : ", nama_lengkap[0:10:2])

# item paling kecil
print("paling kecil : ", min(nama_lengkap))
# item paling besar
print("paling besar : ", max(nama_lengkap))

"""Setiap karakternya sudah ditetapkan jumlah pada ASCII CODE semisalnya
spasi itu sendiri sudah bernilai 32 dan huruf y bernilai 121,
untuk yang kapital dan huruf kecil pun berbeda, jika y adalah 121, maka Y adalah 89
maka min/max itu dihitung dari seberapa besar atau kecilnya nilai dari karakter tersebut"""

ascii_code = ord(" ")
print("Nilai spasi pada ASCII code adalah ", str(ascii_code))
data_y = 121
print("Char dari ASCII 121 adalah ", chr(data_y))
data_Y = 89
print("Char dari ASCII 89 adalah ", chr(data_Y))


# 4. Operator dalam bentuk method

data = "celestea"
jumlah = data.count("e")
print("Jumlah e pada " + data + " = " + str(jumlah))