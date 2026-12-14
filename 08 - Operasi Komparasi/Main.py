# Operasi Komparasi

# Setiap hasil dari operasi komparasi akan menjadi type boolean


""" Operator Komparasi
    1. > (Lebih dari)
    2. < (Kurang dari)
    3. >= (Lebih dari sama dengan)
    4. <= (Kurang dari sama dengan)
    5. == (Sama dengan)
    6. != (Tidak sama dengan)
    7. Is (Persamaan dengan variabel)
    8. Is Not (Tidak sama dengan variabel)
"""
"""
Is / Is Not sedikit berbeda dengan komparasi lainnya
perbedaan komparasi tersebut didasari dari perbandingannya terhadap apa

jika komparasi [<, >, <=, >=, ==, !=] adalah perbandingan secara literal, seperti
apakah variabel tersebut memiliki value yang sama atau tidak, lebih atau kurang, etc

sedangkan komparasi [Is / is Not] adalah perbandingan dari variabel, seperti
apakah variabel tersebut sama atau tidaknya pada variabel yang lainnya
"""

# DICTIONARY 1
a = 4
b = 2

# Lebih dari [>]
print("==== Lebih dari [>]")
hasil = a > 3
print(a, '>', 3, '=', hasil)
hasil = b > 3
print(b, '>', 3, '=', hasil)
hasil = b > 2
print(b, '>', 2, '=', hasil)

# Kurang dari [<]
print("==== Kurang dari [<]")
hasil = a < 3
print(a, '<', 3, '=', hasil)
hasil = b < 3
print(b, '<', 3, '=', hasil)
hasil = b < 2
print(b, '<', 2, '=', hasil)

# Lebih dari sama dengan [>=]
print("==== Lebih dari sama dengan [>=]")
hasil = a >= 3
print(a, '>=', 3, '=', hasil)
hasil = b >= 3
print(b, '>=', 3, '=', hasil)
hasil = b >= 2
print(b, '>=', 2, '=', hasil)

# kurang dari sama dengan [<=]
print("==== Kurang dari sama dengan [<=]")
hasil = a <= 3
print(a, '<=', 3, '=', hasil)
hasil = b <= 3
print(b, '<=', 3, '=', hasil)
hasil = b <= 2
print(b, '<=', 2, '=', hasil)

# Sama dengan [==]
print("==== Sama dengan [==]")
hasil = a == 3
print(a, '==', 3, '=', hasil)
hasil = b == 3
print(b, '==', 3, '=', hasil)
hasil = b == 2
print(b, '==', 2, '=', hasil)

# Tidak sama dengan [!=]
print("==== Tidak sama dengan [!=]")
hasil = a != 3
print(a, '!=', 3, '=', hasil)
hasil = b != 3
print(b, '!=', 3, '=', hasil)
hasil = b != 2
print(b, '!=', 2, '=', hasil)

# Is / Is Not
print("==== KOMPARASI IS / IS NOT")

"""
Setiap variabel memiliki datanya yamg tersimpan sebagai memomry,
memory tersebut akan didata melalui id yang diformat menjadi hex,
dan setiap variabel yang memiliki valuenya akan berubah menjadi object identity.

object identity bisa digunakan secara terus menerus ke line manapun,
sehingga, jika object identity itu diubah valuenya maka akan berubah juga idnya,
seperti pada dictionary 1 dan dictionary 2.

apabila suatu object identity memiliki value yang sama, maka
python sendiri akan mengoptimalka dengan meletakkan hex-id yang sama.
itu sebabnya, dengan meng-komparasi IS / IS NOT itu membandingkan
apakah object identity tersebut memiliki kesamaan hex-id nya atau tidak
jika sama, maka [is] adalah true, jika beda, maka [is] adalah false.
"""

print("==== Object Identity [IS]")

# DICTIONARY 2
a = 5
b = 5

print('nilai a =', a, ', id = ', hex(id(a)))
print('nilai b =', b, ', id = ', hex(id(b)))

hasil = a is b
print("a is not b =", hasil)

# DICTIONARY 3
a = 5
b = 6

print('nilai a =', a, ', id = ', hex(id(a)))
print('nilai b =', b, ', id = ', hex(id(b)))

hasil = a is b
print("a is not b =", hasil)


print("==== Object Identity [IS NOT]")

# DICTIONARY 4
a = 5
b = 5

print('nilai a =', a, ', id = ', hex(id(a)))
print('nilai b =', b, ', id = ', hex(id(b)))

hasil = a is not b
print("a is not b =", hasil)

# DICTIONARY 5
a = 5
b = 6

print('nilai a =', a, ', id = ', hex(id(a)))
print('nilai b =', b, ', id = ', hex(id(b)))

hasil = a is not b
print("a is not b =", hasil)
