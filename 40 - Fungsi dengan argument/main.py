'''FUNGSI DENGAN ARGUMEN(Input)'''

# Template
# def nama_fungsi(argument):
#     Badan fungsi



def hello_world(nama):
    '''FUNGSI Hello World menerima input dengan variable nama'''
    print(f"Selamat datang dunia wahai {nama}")

hello_world("Deyrn")
hello_world("Celes")

# Program tambah

def tambah(angka_1,angka_2):
    '''Fungsi Operasi matematika'''
    hasil = angka_1 + angka_2
    print(f"{angka_1} + {angka_2} = {hasil}")

tambah(1,5)
tambah(100000,5)


# Fungsi List

def anggota(anggota_peserta):
    '''Fungsi List'''
    data_peserta = anggota_peserta.copy()
    for peserta in data_peserta:
        print(f"Welcome {peserta}")

list_peserta = ["Dey", "Emu", "Saw"]
# list berada di luar fungsi karena list bisa lebih fleksibel apabila kita ingin memodifikasi isi dari list

anggota(list_peserta)