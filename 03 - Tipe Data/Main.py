# dengan assignment seperti a = 10,
# yang di mana [a] adalah variebel, [=] adalah sama dengan / assignment, [10] adalah value / nilainya
# contoh variabel
a = 10
print("data a:", a)

# tipe data : interger / int
# interger merupakan angka satuan tanpa ada desimal
# class adalah type-nya / tipe-nya
 
data_integer = 1
print("data:", data_integer)
print("- bertipe:", type(data_integer))


# tipe data : float
# float merupakan angka yang berdesimal
data_float = 3.6
print("data:", data_float)
print("- bertipe:", type(data_float))

# tipe data : string / str
# string merupakan kumpulan karakter atau sebuah kata
data_string = "celes"
print("data:", data_string)
print("- bertipe:", type(data_string))

# tipe data : boolean / bool
# boolean merupakan biner antara true atau false
data_bool = False
print("data:", data_bool)
print("- bertipe:", type(data_bool))

## tipe data khusus

# bilangan kompleks
# merupakan bilangan dengan imajiner, saat run akan muncul huruf [j]
data_complex = complex(5,6)
print("data:", data_complex)
print("- bertipe:", type(data_complex))

# tipe data dari bahasa program C
# dengan cara mengimport dari bahasa C ke python
# karena bahasa python berawal dari bahasa C 

from ctypes import c_double, c_long, c_char

data_c_double = c_double(10.5)
print("data:", data_c_double)
print("- bertipe:", type(data_c_double))