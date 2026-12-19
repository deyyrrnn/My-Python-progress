# Latihan Percabangan

# Kalkulator Sederhana
print(20*"=")
print("Kalkulator Sederhana")
print(20*"="+"\n")

angka_1 = float(input("Angka pertama : "))
operator = input("Operator(+ - x /) : ")
angka_2 = float(input("Angka kedua : "))

# percabangan
if operator == "+":
    hasil = angka_1 + angka_2
    print(f"Hasilnya adalah : {hasil}")
elif operator == "-":
    hasil = angka_1 - angka_2
    print(f"Hasilnya adalah : {hasil}")
elif operator == "x" or "*":
    hasil = angka_1 * angka_2
    print(f"Hasilnya adalah : {hasil}")
elif operator == "/":
    hasil = angka_1 / angka_2
    print(f"Hasilnya adalah : {hasil}")
else:
    print("Operator salah atau tidak ditemukan")
