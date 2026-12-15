# OPERATOR BITWISE / BINER
"""
BITWISE merupakan operasi masing-masing bit
dengan cara mengolah angka bulat (integer) langsung pada tingkat bit
simpelnya memanipulasi suatu nilai menggunakan angka biner"""

a = 9
b = 5

# Bitwise OR [|]
c = a | b
print("\n=========OR=========") # Jika ada Nilai true, maka true
print("Nilai =", a, ", binary :",format(a,"08b"))
print("Nilai =", b, ", binary :",format(b,"08b"))
print("–––––––––––––––––––––––––––––––– [|]")
print("Nilai =", c, ", binary :",format(c,"08b"))

# Bitwise AND [&]
c = a & b
print("\n=========AND=========") # Jika ada Nilai false, maka false
print("Nilai =", a, ", binary :",format(a,"08b"))
print("Nilai =", b, ", binary :",format(b,"08b"))
print("–––––––––––––––––––––––––––––––– [&]")
print("Nilai =", c, ", binary :",format(c,"08b"))

# Bitwise XOR [^]
c = a ^ b
print("\n=========XOR=========") # Jika ada Nilai berbeda, maka true
print("Nilai =", a, ", binary :",format(a,"08b"))
print("Nilai =", b, ", binary :",format(b,"08b"))
print("–––––––––––––––––––––––––––––––– [^]")
print("Nilai =", c, ", binary :",format(c,"08b"))

# Bitwise NOT [~]
c = ~a
print("\n=========NOT=========") # Berkebalikan dari nilainya /w note
print("Nilai =", a, ", binary :",format(a,"08b"))
print("–––––––––––––––––––––––––––––––– [~]")
print("Nilai =", c, ", binary :",format(c,"08b"))

"""apabila suatu nilai biner di NOT kan, maka hasilnya menjadi minus(yang mana itu aneh)
itu sebabnya jika ingin membalikkan nilai biner, itu menggabungkannya dengan OR
namun dengan catatan, nilai tersebut berupa binary"""

print("–––––––––––––––––––––––––––––––– [^]")
d = 0b00001001 # merupakan biner dari 9
e = 0b11111111
print("Nilai =", d^e, ", binary :",format(d^e,"08b"))


# Shifting

# Shift right [>>] 
# adalah merubah nilai biner dengan matematika pembagian
c = a >> 2
print("\n=========RIGHT=========")
print("Nilai =", a, ", binary :",format(a,"08b"))
print("–––––––––––––––––––––––––––––––– [>>]")
print("Nilai =", c, ", binary :",format(c,"08b"))
# dari data diatas, itu sama seperti 9/2^2

# Shift left [<<]
#adalah merubah nilai biner dengan matematika perkalian
c = a << 2
print("\n=========LEFT=========")
print("Nilai =", a, ", binary :",format(a,"08b"))
print("–––––––––––––––––––––––––––––––– [<<]")
print("Nilai =", c, ", binary :",format(c,"08b"))
# dari data diatas, itu sama seperti 9x2^2
