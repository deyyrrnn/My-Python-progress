# Operator Assignment
# adalah operasi yang dapat dilakuka dengan penyingkatan
# seperti operasi yang ditambah dengan assignment

a = 5 # adalah assignment
print("Nilai a = ", a)

# Perhitungan sederhana
print("\n======PERHITUNGAN SEDERHANA")
a += 1 # simplifide dari [a = a + 1]
print("Nilai a +=1, menjadi nilai :", a)

a -= 2 # simplified dari [a = a - 2]
print("Nilai a -=2, menjadi nilai :", a)

a *= 5 # simplified dari [a = a * 2]
print("Nilai a *=5, menjadi nilai :", a)

a /= 2 # simplified dari [a = a / 2]
print("Nilai a /=2, menjadi nilai :", a)



# Perhitungan aritmatika
print("\n======PERHITUNGAN ARITMATIKA")
# Modulus
b = 10
print("nilai b =", b)
b %= 3 # simplified dari [b = b % 3]
print("Nilai b %=3, menjadi nilai :", b)

# Floor Division
b = 10
print("nilai b =", b)
b //= 3 # simplified dari [b = b // 3]
print("Nilai b //=3, menjadi nilai :", b)

# Eksponen / perpangkatan
a = 5
print("nilai b =", b)
a **= 3 # simplified dari [a = a ** 3]
print("Nilai a **=3, menjadi nilai :", a)



# Operasi Bitwise
print("\n======OPERASI BITWISE DENGAN LOGIKA")

# Bitwise OR
# Jika ada true, maka true
c = True
print("nilai c =", c)
c |= False # simplified dari [c = c  | False]
print("Nilai c |=False, menjadi nilai :", c)

c = False
print("\nnilai c =", c)
c |= False # simplified dari [c = c  | False]
print("Nilai c |=False, menjadi nilai :", c)

# Bitwise AND
# Jika ada false, maka false
c = True
print("\nnilai c =", c)
c &= False # simplified dari [c = c  & False]
print("Nilai c &=False, menjadi nilai :", c)

c = True
print("\nnilai c =", c)
c &= True # simplified dari [c = c  & False]
print("Nilai c &=True, menjadi nilai :", c)

# Bitwise XOR
# Jika ada berbeda, maka false
c = True
print("\nnilai c =", c)
c ^= False # simplified dari [c = c  ^ False]
print("Nilai c ^=False, menjadi nilai :", c)

c = True
print("\nnilai c =", c)
c ^= True # simplified dari [c = c  ^ False]
print("Nilai c ^=True, menjadi nilai :", c)



# Operasi Shifting Biner
print("\n======OPERASI SHIFTING BINER")

# Shift Right
# Nilai dibagi nilai
d = 0b0100
print('\nnilai d =', d, "biner :", format(d, '04b'))
d >>= 2 # simplified dari [d = d >> 2]
print("Nilai d >>=2, menjadi nilai :", d, 'biner :', format(d, '04b'))


# Shift Left
# Nilai dikali nilai
d = 0b0100
print('\nnilai d =', d, "biner :", format(d, '04b'))
d <<= 1 # simplified dari [d = d << 2]
print("Nilai d <<=1, menjadi nilai :", d, 'biner :', format(d, '04b'))