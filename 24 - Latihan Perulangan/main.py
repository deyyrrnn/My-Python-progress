# Latihan Perulangan membuat segitiga

sisi = int(input("Masukkan angka : "))
karakter = str(input("Masukkan satu karakter : "))


# Menggunakan for(loop)
print(7*"="+"FOR LOOP"+"="*7)
count = 1 # dummy variable
for i in range(sisi):
    print(karakter * count)
    count += 1

print("\n")

# Menggunakan while(loop)
print(7*"="+"WHILE LOOP"+"="*7)
count = 1 # dummy variable
while True:
    print(karakter * count)
    count += 1
    if count > sisi:
        break

print("\n")

## Menggunakan angka ganjil saja
print(7*"="+"ODD ONLY"+"="*7)
count = 1 # dummy variable
while True:
    if count % 2:
        print(karakter * count)
        count += 1
    else:
        count += 1
        continue

    if count >= sisi:
        break

print("\n")

## Menjadi segitiga sama kaki
print(7*"="+"SEGITIGA SAMA KAKI"+"="*7)
count = 1 # dummy variable
while True:
    if count % 2:
        print((karakter * count).center(sisi))
        count += 1
    else:
        count += 1
        continue

    if count >= sisi:
        break