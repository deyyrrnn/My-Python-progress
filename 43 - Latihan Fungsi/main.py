'''LATIHAN FUNGSI'''

import os

# # program menghitung luas dan keliling persegi panjang

# # membuat header program
# os.system("cls")
# print(f"{'PROGRAM MENGHITUNG LUAS':^40}")
# print(f"{'DAN KELILING PERSEGI PANJANG':^40}")
# print(f"{'–'*40:^40}")

# # Mengambil Input User
# LEBAR = int(input("Masukkan angka lebar: "))
# PANJANG = int(input("Masukkan angka panjang: "))

# # PROGRAM MENGHITUNG LUAS
# LUAS = PANJANG*LEBAR
# KELILING = 2*(PANJANG+LEBAR)

# # tampilkan hasilnya
# print(f"hasil perhitungan LUAS = {LUAS}")
# print(f"hasil perhitungan KELILING = {KELILING}")

def header():
    '''Fungsi Header'''
    os.system("cls")
    print(f"{'PROGRAM MENGHITUNG LUAS':^40}")
    print(f"{'DAN KELILING PERSEGI PANJANG':^40}")
    print(f"{'–'*40:^40}")

def input_user():
    '''Fungsi Input'''
    lebar = int(input("Masukkan angka lebar: "))
    panjang = int(input("Masukkan angka panjang: "))

    return lebar, panjang

def hitung_luas(panjang,lebar):
    '''Fungsi Luas'''
    return panjang*lebar

def hitung_keliling(lebar,panjang):
    '''Fungsi Keliling'''
    return 2*(lebar+panjang)

def display(message,value):
    '''Fungsi Display'''
    print(f"hasil perhitungan {message} = {value}")


# PROGRAM UTAMA
while True:
    header()
    opsi = input("pilihan(1/2):\n1. Luas\n2. Keliling\n== ")
    
    if opsi == '1':
        LEBAR, PANJANG = input_user()
        LUAS = hitung_luas(LEBAR,PANJANG)   
        display("Luas", LUAS)
    elif opsi == '2':
        LEBAR, PANJANG = input_user()
        KELILING = hitung_keliling(LEBAR,PANJANG)
        display("Keliling", KELILING)
    else:
        print("Pilihan tidak tersedia")
        pass

    isContinue = input("Apakah Lanjut? (y/n)")
    if isContinue == "n":
        break
print("END PROGRAM")