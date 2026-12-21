# DEEPCOPY NESTED LIST

data_0 = [1,2]
data_1 = [3,4]

data_2D = [data_0, data_1,10]
data_2D_copy = data_2D.copy()

print(f"Data = {data_2D}")
print(f"Data Copy = {data_2D_copy}")

# Mengambil data dari nested list
data = data_2D[1][0]
print(f"Data = {data}")

# Addres Variabel
print(f"Address asli = {hex(id(data_2D))}")
print(f"Address copy = {hex(id(data_2D_copy))}")

print("address dari member ke-1")
print(f"Address asli = {hex(id(data_2D[0]))}")
print(f"Address copy = {hex(id(data_2D_copy[0]))}")

data_2D[1][0] = 5
data_2D[2] = 9
print(f"Data asli = {data_2D}")
print(f"Data Copy = {data_2D_copy}")

"""Dikarenakan melakukan .copy() itu tidak membuat list di dalam list berbeda secara id,
jadi yang bisa dilakukan adalah dengan deepcopy.
Dengan melakukan deepcopy akan membuat salinan baru secara menyeluruh, termasuk seluruh list di dalamnya.
Semua bagian akan memiliki id memori yang benar-benar terpisah,
sehingga perubahan di list salinan tidak akan memengaruhi list asli"""

print("\nSetelah di deepcopy")

from copy import deepcopy

data_2D = [data_0, data_1,10]
data_2D_deepcopy = deepcopy(data_2D)

print(f"Address asli = {hex(id(data_2D))}")
print(f"Address deep = {hex(id(data_2D_deepcopy))}")

print("address dari member ke-1")
print(f"Address asli = {hex(id(data_2D[0]))}")
print(f"Address deep = {hex(id(data_2D_deepcopy[0]))}")


data_2D[1][0] = 30
print(f"Data asli = {data_2D}")
print(f"Data Copy = {data_2D_copy}")
print(f"Data Deep = {data_2D_deepcopy}")
