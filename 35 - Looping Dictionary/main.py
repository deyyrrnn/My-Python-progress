# Looping Dictionary

member_404 = {
    '001':'Deyrn',
    '002':'Celeste',
    '003':'Naoko',
    '004':'Emunisasi',
    '005':'Sawada'
}

## Looping for -> hanya mengeksekusi key nya saja

for tomodachi in member_404:
    print(tomodachi)


# Operator untuk mengambil item / iterasi / iterables

# FOR LOOPING dict_key
keys = member_404.keys()
print(keys) # yang muncul hanya key tanpa value

for key in member_404.keys():
    print(member_404.get(key))


# FOR LOOPING dict_value
values = member_404.values()
print(values) # yang muncul hanya value tanpa key

for value in member_404.values():
    print(value)

# FOR LOOPING dict_items
items = member_404.items()
print(items) # yang muncul key dan value

for item in member_404.items():
    print(item)

# FOR LOOPING FULL DICTIONARY (KEY & VALUE)
for key,value in member_404.items():
    print(f"Code : {key}\nName : {value}\n\n")