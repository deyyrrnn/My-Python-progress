## TEKNIK MENDUPLIKAT LIST

a = ['Dey', 'Emu', 'Pedd', 'Sawa', 'Jor', 'Xal']
print(f"a = {a}")

b = a # pass by reference
print(f"b = {b}")

# Merubah member dari list a

a[0] = 'Deyrn'
b.sort()
print(f"a = {a}")
print(f"b = {b}")

"""Kedua variabel akan berjalan bersamaan sehingga
apabila kita mengubah list dari a, dan b adalah a,
maka variabel b akan mengikut apapun perubahan dari variable a
hal tersebut terjadi karena ada kesamaan pada memory address dari kedua variabel tersebut"""

# Memory address dari kedua list variabel a dan b
print(f"address a = {hex(id(a))}")
print(f"address b = {hex(id(b))}")


# Menduplikat list dengan COPY

print("membuat list c dengan a.copy()")
c = a.copy() # full duplikat / data baru

print(f"address a = {hex(id(a))}")
print(f"address b = {hex(id(b))}")
print(f"address c = {hex(id(c))}")

print(f"a = {a}")
print(f"b = {b}")
print(f"c = {c}")

print("Mengubah data duplikat")
c[1] = 'Emunisasi'
print(f"a = {a}")
print(f"b = {b}")
print(f"c = {c}")
