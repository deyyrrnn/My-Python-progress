# Cara Input data dari User

data = input("Nama: ")
# data yang dimasukkan pasti menjadi data string

print("data =", data, "| type =" , type(data))

# jika ingin mengambil data integer atau float,
# maka gunakan dengan cara Casting

data_int = int(input("Angka: "))
data_float = float(input("Angka dengan desimal: "))

print("data =", data_int, "| type =" , type(data_int))
print("data =", data_float, "| type =" , type(data_float))

# Boolean

"""data boolean akan terbaca sebagai apapun itu
Pilih angka 1 atau 0 maka tetap dibaca sebagai True
maka, untuk memperbaikinya adalah dengan menggunakan double casting"""

Data_boolean = bool(int(input("Biner [1] / [0]: ")))

print("data =", Data_boolean, "| type =" , type(Data_boolean))