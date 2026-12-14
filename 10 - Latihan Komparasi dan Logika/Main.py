# Latihan Komparasi dan Logika

# membuat gabungan area renrag dari angka

# ++++++3----------10++++++

inputUser = float(input("""1. Masukkann angka yang bernilai
kurang dari 3, atau 
lebih dari 10 : """))

# ++++++3----------------
# Memeriksa angka kurang dari 3

Kurang_dari_3 = (inputUser <= 3)


#--------------10++++++
lebih_dari_10 = (inputUser >= 10)


# ++++++3----------10++++++

isCorrect = Kurang_dari_3 or lebih_dari_10
print("angka dikategorikan sebagai :", isCorrect)

print("\n", 10*"=", "\n")
# -----3++++++++10-----
# Kasus Irisan

inputUser = float(input("""2. Masukkan angka yang bernilai
lebih dari 3 dan
kurang dari 10 : """))
# ------3++++++++++++++
lebih_dari_3 = (inputUser > 3)
# ++++++++++++10------
kurang_dari_10 = (inputUser < 10)

# -----3++++++++10-----
isCorrect = lebih_dari_3 and kurang_dari_10
print("angka dikategorikan sebagai :", isCorrect)