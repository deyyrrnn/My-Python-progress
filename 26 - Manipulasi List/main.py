## Operasi manipulasi list

# index  0(-3)  1(-2)   2(-1)
data = ['Emu', 'Sawa', 'Jor']

#mengambil data dari list
data_0 = data[0]
print(f"data dengan index 0 adalah {data_0}")

data_terakhir = data[-1]
print(f"data terakhir adalah {data_terakhir}")

# mengambil info jumlah data dalam list
panjang_data = len(data)
print(f"jumlah list pada data adalah {panjang_data}")


## Manipulasi data list

# menambahkan item pada list sesuai posisi
print(f"data sebelum ditambah = \n{data}")

# menambah data di awal menggunakan .insert(index, item)
data.insert(0,"Dey")
print(f"data sesudah ditambah = \n{data}")

# menambah data di tengah menggunakan .insert(index, item)
data.insert(2,"Pedd")
print(f"data sesudah ditambah = \n{data}")

# menambah data di akhir menggunakan .append(item)
data.append("Xal")
print(f"data sesudah ditambah = \n{data}")

# menambahkan list dengan list
data_baru = ['Rain', 'Celes', 'Naoko', 'Hera', 'Jihan', 'Anggie']
data.extend(data_baru)
print(f"data gabungan dengan data baru = \n{data}")

# Merubah data dengan mengganti item pada index
data[0] = "Deyrn"
print(f"hasil dari perubahan data sebelumnya = \n{data}")

# menghilangkan data dari list
# remove berdasarkan item
data.remove("Jihan") # item wajib sesuai dengan karakter yang tersedia pada list data
print(f"hasil dari data yang dihapus = \n{data}")

# remove berdasarkan index. jika tidak memasukkan index, maka yang terhapus adalah yang paling terakhir
data_akhir = data.pop()
print(f"hasil dari data yang dihapus = \n{data}")

print(f"data yang dikeluarkan dari list adalah {data_akhir}")