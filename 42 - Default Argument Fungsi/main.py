'''DEFAULT ARGUMENT'''

# def nama_fungsi(argument):
# def nama_fungsi(argument = nilai default):


## CONTOH 1
def say_hallo(nama = "Kamu"):
    '''Funsi dengan default argument'''
    print(f"Hallo {nama}")

say_hallo("Deyrn")
say_hallo()

## CONTOH 2
def sapa_dia(nama, pesan =  "Apa Kabar?"):
    '''Fungsi dengan gabungan input biasa dan default'''
    print(f"Hai {nama}, {pesan}")

sapa_dia("Deyrn","You okay?")
sapa_dia("Deyrn")

## CONTOH 2
def hitung_pangkat(angka,pangkat=3):
    hasil = angka**pangkat
    return hasil

print(hitung_pangkat(2,2))

hasil = hitung_pangkat(2)
print(hasil)

hasil = hitung_pangkat(angka=5,pangkat=2)
print(hasil)


## CONTOH 4

def fungsi(input1=1,input2=2,input3=3,input4=4):
    hasil = input1 + input2 + input3 + input4
    return hasil

print(fungsi())
print(fungsi(input4=10))
