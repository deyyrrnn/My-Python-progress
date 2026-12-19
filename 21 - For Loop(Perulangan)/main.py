# Perulangan(Loop) / For
# # for loop: cocok untuk list, tuple, atau range
# Rumus FOR
# for {variabel a} in {variabel b}:
#     aksi

# Loop dengan List
list_angka = [0, 2, 4, 8, 10] # ini adalah list

for i in list_angka:
    print(f"i sekarang angka -> {i}")
print("End Program List\n")

# Loop dengan Range
range_angka = range(5) # range dimulai dari angka 0 sebanyak 5 nomor

for i in range_angka:
    print(f"i sekarang angka -> {i}")
print("End Program Range 1\n")

# Loop dengan Range
range_angka = range(1,5) # range dari 0 namun dimulai dari nomor pilihan

for i in range_angka:
    print(f"i sekarang angka -> {i}")
print("End Program Range 2\n")

# menggunakan string

data_str = "Gelo cemles"

for huruf in data_str:
    print(huruf)


print("End Program String\n")