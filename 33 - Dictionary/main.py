# List -> array, yaitu mengakses data dengan menggunakan index

# Contoh List dan akses dengan index
data_list = ['Dey', 'Emu', 'Sawa']
print(data_list[1])

# Dictionary (dict) -> associative array
# yaitu, mengakses dengan menggunakan identifier -> [key]

data_dict = {
    'key':'value',
    'D':'Deyrn',
    'M':'Emu',
    'S':'Sawa',
    'nmbr':100,
    'list':data_list,
}

"""Dictionary adalah advance dari sebuah assignment serta list
dikarenakan di dalam dict bisa dimasukkan data apapun seperti string, int, boolean,
data list, bahkan dictionary di dalam dictionary. Asalkan terdapat key pada value indexnya"""

print(data_dict['D'])
print(data_dict['nmbr'])
print(data_dict['list'])