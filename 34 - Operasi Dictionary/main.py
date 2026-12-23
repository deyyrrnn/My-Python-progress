# OPERATOR DICTIONARY

data_dict = {
    '001':'Deyrn',
    '002':'Wise',
    '003':'Altarra'
}

## Panjang dictionary

LENDICT = len(data_dict)
print(f"panjang dari dictionary = {LENDICT}")

## Mengecek key exist atau tidak

KEY = '004'
CHECKKEY = KEY in data_dict
print(f"apakah {KEY} ada pada data_dict: {CHECKKEY}")

## Mengakses value dengan get -> wajib menggunakan .get() untuk memastikan variabel tersebut dict atau bukan

print(data_dict['001'])     # Jangan gunakan untuk data dict

print(data_dict.get('001')) # Gunakan ini untuk mangkses index value pada data dict

print(data_dict.get('004', "Key tidak ditemukan"))
# Apabila tidak ada index value, maka outputnya none / masukkan kata setelah kolom key

## Mengupdate data

# Contoh salah
data_dict['001'] = "Deyrn Targaryen"
print(data_dict)
data_dict['004'] = 'Xalvaric'
print(data_dict)

# Contoh benar
data_dict.update({'002':'Reimuze'}) # apabila terdapat keynya, maka valuenya akan terupdate
print(data_dict)
data_dict.update({'005':'Asterion'}) # apabila tidak terdapat key dan valuenya, maka akan ditambahkan ke dalam list dictionary
print(data_dict)

## Delete data pada dictionary

del data_dict['001']
print(data_dict)