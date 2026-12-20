# Tugas membuat ketupat

sisi = int(input("Masukkan angka : "))
karakter = str(input("Masukkan satu karakter : "))

print(7*"="+"KETUPAT"+"="*7)
count = 1 # dummy variable
# bagian atas ketupat
while count <= sisi:
    if count % 2:
        print((karakter * count).center(sisi))
    count += 1

# bagian bawah ketupat
if sisi % 2:          # Jika sisi ganjil
    count = sisi - 2
else:                 # Jika sisi genap
    count = sisi - 3

while count >= 1:
    if count % 2:
        print((karakter * count).center(sisi))
    count -= 1
