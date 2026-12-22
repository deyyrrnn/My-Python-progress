## LOOPING DARI LIST

# For Loop // Short Version
# for: mengulang langsung setiap elemen dalam list.
print("FOR LOOP(SHORT)")
kumpulan_angka = [4,3,2,5,6,1]

for angka in kumpulan_angka:
    print(f"Angka = {angka}")

peserta = ["Dey", "Emu", "Sawa", "Jor"]

for nama in peserta:
    print(f"Nama Peserta: {nama}")

# For Loop dan range // Complex Version
# for + range/len: mengulang berdasarkan indeks list.
print("\nFOR LOOP & RANGE(COMPLEX)")
kumpulan_angka = [10,5,4,2,6,5]
panjang = len(kumpulan_angka)

for i in range(panjang):
    print(f"angka = {kumpulan_angka[i]}")


# While Loop
# while: mengulang selama kondisi benar; perbarui indeks agar berhenti.
print("\nWHILE LOOP")
kumpulan_angka = [10,5,4,2,6,5]
panjang = len(kumpulan_angka)
i = 0
while i < panjang:
    print(f"Angka = {kumpulan_angka[i]}")
    i += 1


# List Comprehension // berguna untuk membuat list baru yang berpatokan pada list utama
# list comprehension: membuat list baru dari setiap elemen list.
print("\nLIST COMPREHENSION")

data = ['Dey',1,2,3,'Celes']
[print(f"data = {i}") for i in data]

kumpulan_angka = [10,5,4,2,6,5]
angka_kuadrat = [i**2 for i in kumpulan_angka]
print(angka_kuadrat)


# Menggunakan Enumerate //
# enumerate: mengulang sambil mendapatkan indeks dan nilai.
print("\nENUMERATE")

data_list = ['Dey',1,2,3,'Celes']
for index,data in enumerate(data_list):
    print(f"Index = {index}, data = {data}")