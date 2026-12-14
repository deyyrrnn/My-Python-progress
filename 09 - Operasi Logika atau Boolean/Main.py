# Operasi Logika atau Boolean

"""
Macam-macam operasi Logika :
    1. not
    2. or
    3. and
    4. xor
"""

print("==== NOT ====")

# NOT merupakan kebalikan dari data awal

#DICTIONARY [not]
a = True
c = not a
print(a, '=', a)
print('--- NOT')
print(c, '=', c)


print("==== OR ====")

# Jika ada true, maka true

#DICTIONARY [or] 1
a = True
b = True
c = a or b
print(a,' OR', b, ' =', c)

#DICTIONARY [or] 2
a = False
b = False
c = a or b
print(a,'OR', b, '=', c)

#DICTIONARY [or] 3
a = True
b = False
c = a or b
print(a,' OR', b, '=', c)

#DICTIONARY [or] 4
a = False
b = True
c = a or b
print(a,'OR', b, ' =', c)



print('==== AND =====')

# Jika ada false, maka false

#DICTIONARY [AND] 1
a = True
b = True
c = a and b
print(a,' and', b, ' =', c)

#DICTIONARY [AND] 2
a = False
b = False
c = a and b
print(a,'and', b, '=', c)

#DICTIONARY [AND] 3
a = True
b = False
c = a and b
print(a,' and', b, '=', c)

#DICTIONARY [AND] 4
a = False
b = True
c = a and b
print(a,'and', b, ' =', c)



print('==== XOR =====')

# Jika berbeda, maka true

#DICTIONARY [xor(^)] 1
a = True
b = True
c = a ^ b
print(a,' xor', b, ' =', c)

#DICTIONARY [xor] 2
a = False
b = False
c = a ^ b
print(a,'xor', b, '=', c)

#DICTIONARY [AND] 3
a = True
b = False
c = a ^ b
print(a,' xor', b, '=', c)

#DICTIONARY [AND] 4
a = False
b = True
c = a ^ b
print(a,'xor', b, ' =', c)
