''' Fungsi dengan Return '''

# template fungsi dengan kembalian
# def nama_fungsi(argumen):
#       Badan Fungsi
#       return output

# fungsi kuadrat

def kuadrat(input_angka):
    ''' Fungsi Kuadrat '''
    output_kuadrat = input_angka**2
    return output_kuadrat

y = kuadrat(5)
print(y)
print(kuadrat(6))

z = 10 + kuadrat(7)
print(z)

# Fungsi tambah dengan return
def fungsi_tambah(angka_1,angka_2):
    '''Fungsi Return dengan Multi Input'''
    return angka_1 + angka_2

a = fungsi_tambah(1,11)
print(a)

# Fungsi dengan return banyak

def operasi_mtk(angka_1,angka_2):
    tambah = angka_1 + angka_2
    kurang = angka_1 - angka_2
    kali = angka_1 * angka_2
    bagi = angka_1 / angka_2

    return tambah,kurang,kali,bagi

k,l,m,n = operasi_mtk(1,2)

print(f"Hasil Tambah = {k}")
print(f"Hasil Kurang = {l}")
print(f"Hasil Kali = {m}")
print(f"Hasil Kurang = {n}")