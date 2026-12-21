## ––– LIST –––

# Kumpulan data angka
data_angka = [1, 5, 2, 3]
print(data_angka)

# Kumpulan data string
data_string = ["Dey", "Sawa", "Emu"]
print(data_string)

# Kumpulan data boolean
data_boolean = [True, False, True, True]
print(data_boolean)

# Kumpulan data campuran
data_campuran = [1, "Ehh bang led", 2, "cewemles", True, "aku", False]
print(data_campuran)


## Cara alternatif dengan membuat range

data_range = range(0,10,2)
print(data_range)
data_range = list(data_range)
print(data_range)


# Membuat list dengan for loop
list_for = [i**2 for i in range(0,10)]

"""jadi list dari nilai i yang dipangkat 2 lalu nilai i adalah range dari 0 sebanyak 10 angka
maka hasilnya adalah nilai yang sudah dikuadratkan """

print(list_for)

# membuat list menggunakan for if
list_for_if = [i for i in range(10)
               if i != 5]

"""jadi nilai i adalah range dari 0 sebanyak 10 angka
lalu jika nilai i tidak sama dengan 5,
maka tidak sama dengan atau operator lainnya berfungsi sebagai filter"""

print(list_for_if)

# Memfilter angka genap saja
list_for_if = [i for i in range(10)
               if i%2 ==0 ]

"""Jadi nilai i adalah range dari 0 sebanyak 10 angka (0 sampai 9).
Lalu nilai i dimodulus (dicari sisa pembagiannya) dengan angka 2.
Apabila hasil sisa pembagiannya sama dengan 0,
maka nilai i dimasukkan ke dalam list; jika hasilnya tidak sama dengan 0 akan dilewati (tidak dimasukkan)"""

print(list_for_if)

# Memfilter angka ganjil saja
list_for_if = [i for i in range(10)
               if i%2 !=0 ]

"""Jadi nilai i adalah range dari 0 sebanyak 10 angka (0 sampai 9).
Lalu nilai i dimodulus (dicari sisa pembagiannya) dengan angka 2.
Apabila hasil sisa pembagiannya tidak sama dengan 0,
maka nilai i dimasukkan ke dalam list; jika hasilnya sama dengan 0 akan dilewati (tidak dimasukkan)"""

print(list_for_if)