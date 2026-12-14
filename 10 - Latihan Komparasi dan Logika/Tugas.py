# TUGAS 1
# BUATKAN IRISAN ANGKA DIBAWAH INI
# -----0+++++5-----8+++++11-----

print("""TUGAS 1
-----0+++++5-----8+++++11-----""")
inputUser = float(input("Masukkan angka berdasarkan skala di atas :"))

# DICTIONARY
lebih_dari_0 = (inputUser > 0)
kurang_dari_5 = (inputUser < 5)
lebih_dari_8 = (inputUser > 8)
kurang_dari_11 = (inputUser < 11)

# LOGIC
isCorrect = (
lebih_dari_0 and kurang_dari_5) or (lebih_dari_8 and kurang_dari_11)

print("Angka dikategorika sebagai :", isCorrect)

print('\n', 10*'=', '\n')
# TUGAS 2
# BUATKAN IRISAN ANGKA DIBAWAH INI
# +++++0-----5+++++8-----11+++++

print("""TUGAS 2
+++++0-----5+++++8-----11+++++""")
inputUser = float(input("Masukkan angka berdasarkan skala di atas :"))

# DICTIONARY
kurang_dari_0 = (inputUser < 0)
lebih_dari_5 = (inputUser > 5)
kurang_dari_8 = (inputUser < 8)
lebih_dari_11 = (inputUser > 11)

# LOGIC
isCorrect = (
    kurang_dari_0
    or (lebih_dari_5 and kurang_dari_8)
    or lebih_dari_11
)

print("Angka dikategorikan sebagai :", isCorrect)