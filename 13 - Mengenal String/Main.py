# Pengenalan string

data = "ini adalah string"
print(
    data,
    type(data))

# 1. cara membuat string
'''
    1. string bisa digunakan dengan single quote '.....'
    2. string juga bisa digunakan dengan double quote "....."
'''

data = 'Menggunakan single quote'
print(data)
data = "Menggunakan double quote"
print(data)

# Quote juga bisa berada dalam quote apabila itu sebuah dialog
print('celes: "Aku kaya"')
print("vini: 'Aku Kaya'")

#jika str memiliki kata yang berpetik satu, maka gunakan double quote
print("ini adalah hari jum'at")


# 2. Menggunakan tanda [\] Backslash untuk membuat karakter khusus

# Membuat tanda ['] menjadi string
# karena ['] sudah menjadi string, maka gunakan [\] sebagai pembantu karakter khusus
print('ini hari jum\'at')
print('is it g\'day, isn\'t it?')

# Membuat tanda [\] menjadi string
# Karena \ sudah memiliki fungsi khusus, maka gunakan double agar backslash bisa terbaca
print("D:\\Dey's Privacy\\Python")

# Menggunakan Tab sebagai string [\t]
print("dey\t\t\tceles, kejauhan")

# Menggunakan Backspace sebagai string
print("dey\bceles, jadi hilang y nya")

# Mengguakan Enter sebagai string menjadi newline [\n]
print("baris pertama.\nbaris kedua") # LF -> line feed -> unix, linux, mac os
print("baris pertama.\rbaris kedua") # CR -> carriage return -> commodore, acorn, lisp
print("baris pertama.\r\nbaris kedua") # CRLF -> line feed carriage return -> dipakai oleh windows

# 3. String literal atau raw

# caution
print('C:\new folder') # contoh yang salah

# Menggunakan raw string [r"...."] akan menganggap apapun didalam quote menjadi string absolut
print(r'C:\new folder')

# menggunakan multiline untuk literal string["""......"""]
print("""
Nama : Vini
Umur : 21
""")


# Menggunakan combo multiline literal string dan RAW [r"""....."""]
print(r"""
Nama : Celes
Umur : 21
IG   : instagram.com\clesteaa
""")
