# NESTED LIST

data_0 = [1,2]
data_1 = [3,4,5]

# List pada umumnya
data_list_biasa = [1,2,3,4]
print(f"List Biasa = {data_list_biasa}")

# List di dalam list
list_2d = [data_0, data_1, data_list_biasa,6,7]
print(f"List 2D = {list_2d}")

# Contoh Penggunaan Nested List

peserta_0 = ["Deyrn", 24, "Laki-laki"]
peserta_1 = ["Celes", 21, "Wanita"]
peserta_2 = ["Emu",25, "Laki-laki"]

list_peserta = [peserta_0, peserta_1, peserta_2]

print(f"List Peserta = \n{list_peserta}")

for peserta in list_peserta:
    print(f"Nama\t: {peserta[0]}")
    print(f"Umur\t: {peserta[1]}")
    print(f"Gender\t: {peserta[2]}\n")


# Dengan Reference
list_copy = list_peserta.copy()
print(f"peserta = {list_copy}")

peserta_0[0] = "Dey"
print(f"peserta = {list_copy}")
print(f"peserta = {list_peserta}")
