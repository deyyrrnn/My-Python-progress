# OPERASI LIST

data_angka = [1,5,1,4,3,2,4,3,2,3,7,8,9,0]
print(f"data angka = \n{data_angka}")

## count data

jumlah_data_4 = data_angka.count(4)
jumlah_data_3 = data_angka.count(3)

print(f"Jumlah angka 4 pada data angka = {jumlah_data_4}")
print(f"Jumlah angka 3 pada data angka = {jumlah_data_3}")

## ambil posisi data dari index nya
data = ['Dey', 'Emu', 'Pedd', 'Sawa', 'Jor', 'Xal', 'Rain', 'Celes', 'Naoko', 'Hera', 'Jihan', 'Anggie']
print(f"data = \n{data}")

index_celes = data.index('Celes')
index_emu = data.index('Emu')
print(f"Index dari Celes adalah {index_celes}")
print(f"Index dari Emu adalah {index_emu}")

## Mengurutkan sebuah list
# Data List Integer
print(f"data angka sebelum di sortir = \n{data_angka}")

data_angka.sort() # data diurutkan dengan angka terkecil
print(f"data angka setelah di sortir = \n{data_angka}")

# Data List String
print(f"data sebelum di sortir = \n{data}")

data.sort() # data diurutkan berdasarkan alfabet
print(f"data sesudah di sortir = \n{data}")

## Membalik list sort
# Data List Integer
print(f"data angka sebelum di reverse = \n{data_angka}")

data_angka.reverse() # data diurutkan dari terbesar
print(f"data angka setelah di reverse = \n{data_angka}")

# Data List String
print(f"data sebelum di reverse = \n{data}")

data.reverse()
print(f"data sesudah di reverse = \n{data}")