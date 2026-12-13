# Operasi Aritmatika

# ==== DICTIONARY ====
a = 10
b = 3

# operasi tambah / penjumlahan [+]

print("Penjumlahan [+]")
hasil = a + b
print(a, "+", b, "=", hasil)


# operasi kurang / pengurangan[-]

print("Pengurangan [-]")
hasil = a - b
print(a, "-", b, "=", hasil)

# operasi kali / perkalian [*]

print("Perkalian [*]")
hasil = a * b
print(a, "x", b, "=", hasil)

# operasi bagi / pembagian [/]

print("Pembagian [/]")
hasil = a / b
print(a, "/", b, "=", hasil)

# operasi eksponen / pangkat [**]

print("Eksponen [**]")
hasil = a ** b
print(a, "**", b, "=", hasil)

# operasi modulus [%]
"""
modulus merupakan hasil dari sisa pembagian dari suatu bilangan
semisalnya 10 % 3 menghasilkan 1 karena 10 dibagi 3 hasilnya 3 dan menyisakan 1
seperti contoh di bawah
"""
print("Modulus [%]")
hasil = a % b
print(a, "%", b, "=", hasil)

# operasi floor division [//]
"""
floor division merupakan pembagian pada umumnya namun,
membulatkan hasilnya apabila terdapat desimal,
secara tidak langsung mengubah float ke int
"""
print("Floor Division [//]")
hasil = a // b
print(a, "//", b, "=", hasil)

# Prioritas Operasi / Operational Precedence

# ==== Dictionary Priroritas Operasi ====
x = 3
y = 2
z = 4

"""
Pada prioritas operasi, umumnya didahulukan seperti matematika
hanya saja dengan penambahan operasi lainnya seperti
3 ** 2 * 4 + 3 / 2 - 2 % 4 // 3
   9   * 4 + 3 / 2 - 2 % 4 // 3
     36    +   1.5 -   2  // 3
     36    +   1.5 -     0      = 37.5
"""
'''
Urutan Prioritas
    1. (  )
    2. Eksponen [**]
    3. Perkalian & etc [* / ** % //]
    4. Penjumlahan & Pengurangan [+ -]
'''

print("Prioritas Operasi")
hasil = x ** y * z + x / y - y % z // x
print(x, "**", y,"*", z, "+", x, "/", y, "-", y, "%", z, "//", x, "=", hasil)

hasil = (x + z) / y
print('(', x, '+', z, ') /', y, "=", hasil)
