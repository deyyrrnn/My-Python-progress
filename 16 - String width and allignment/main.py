# Width and Multiline

# Data
data_nama = "dey"
data_umur = 24
data_nomor_sepatu = 40
data_tinggi = 160

# String Standard
data_string = f"nama = {data_nama}, umur = {data_umur}, ukuran sepatu = {data_nomor_sepatu}, tinggi badan = {data_tinggi}"
print(5*"="+"Data String Standard"+"="*5)
print(data_string)

# String Multiline (dengan menggunakan enter newline[\n])
data_string = f"nama = {data_nama},\numur = {data_umur},\nukuran sepatu = {data_nomor_sepatu},\ntinggi badan = {data_tinggi}"
print("\n"+5*"="+"Data String Multiline"+"="*5)
print(data_string)

# String Multiline "triplets quote"

data_string = f"""
nama = {data_nama}
umur = {data_umur}
ukuran sepatu = {data_nomor_sepatu}
tinggi badan = {data_tinggi}

"""
print("\n"+5*"="+"Data String Multiline"+"="*5)
print(data_string)

# Width

data_string = f"""
nama          = {data_nama:>5}
umur          = {data_umur:>5}
ukuran sepatu = {data_nomor_sepatu:>5}
tinggi badan  = {data_tinggi:>5}

"""
print("\n"+5*"="+"Data String Multiline"+"="*5)
print(data_string)