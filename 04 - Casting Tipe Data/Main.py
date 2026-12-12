# Casting adalah merubah satu tipe data ke tipe yang lain. 
# Misalnya dari integer ke float, atau dari sting ke integer.
# Tipe-tipe data = Int, str, bool, float

## INTEGER
print("=====INTEGER/INT=====")
data_int = 9;
print("data :", data_int, "type =", type(data_int))
print("===CASTING===")
data_float   = float(data_int) # Akan menabahkan desimal jika valuenya angka
data_str     = str(data_int)   # akan tebaca sebagai karakter saja
data_boolean = bool(data_int)  # akan terbaca menjadi false apabila nilai int = 0
print("data :", data_float, "type =", type(data_float))
print("data :", data_str, "type =", type(data_str))
print("data :", data_boolean, "type =", type(data_boolean))

## FLOAT
print("=====FLOAT=====")
data_float = 6.7;
print("data :", data_float, "type =", type(data_float))
print("===CASTING===")
data_int     = int(data_float)   # akan dibulatkan ke bawah
data_str     = str(data_float)   # akan tebaca sebagai karakter saja
data_boolean = bool(data_float)  # akan terbaca menjadi false apabila nilai float = 0
print("data :", data_int, "type =", type(data_int))
print("data :", data_str, "type =", type(data_str))
print("data :", data_boolean, "type =", type(data_boolean))

## BOOLEAN
print("=====BOOLEAN/BOOL=====")
data_boolean = True;
print("data :", data_boolean, "type =", type(data_boolean))
print("===CASTING===")
data_int     = int(data_boolean)    # Jika data Boolean adalah True maka akan dibaca 1 
data_float   = float(data_boolean)  # Jika data Boolean adalah True maka akan dibaca 1 namun diberi angka desimal
data_str     = str(data_boolean)    # akan terbaca sebagai karakter saja
print("data :", data_int, "type =", type(data_int))
print("data :", data_float, "type =", type(data_float))
print("data :", data_str, "type =", type(data_str))

## STRING
print("=====STRING/STR=====")
data_str = "Celes";
print("data :", data_str, "type =", type(data_str))
print("===CASTING===")
# data_int     = int(data_str)
# data_float   = float(data_str)

"""data float dan interger hanya bisa dibaca atau dicasting
bila data string merupakan karakter bilangan"""

data_boolean = bool(data_str) # akan terbaca false apabila tidak ada karakter pada data string

# print("data :", data_int, "type =", type(data_int))
# print("data :", data_float, "type =", type(data_float))

print("data :", data_boolean, "type =", type(data_boolean))