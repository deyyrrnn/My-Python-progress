import datetime

mahasiswa1 = {
    'nama' : 'Deyrn',
    'nim' : '201110243',
    'sks_lulus' : 130,
    'beasiswa' : False,
    'lahir' : datetime.datetime(2002,10,15)
}

mahasiswa2 = {
    'nama' : 'Celeste',
    'nim' : '201110244',
    'sks_lulus' : 140,
    'beasiswa' : True,
    'lahir' : datetime.datetime(2006,2,23)
}

mahasiswa3 = {
    'nama' : 'Emunisasi',
    'nim' : '201110245',
    'sks_lulus' : 130,
    'beasiswa' : False,
    'lahir' : datetime.datetime(2000,1,1)
}

data_mahasiswa = {
    'MAH001':mahasiswa1,
    'MAH002':mahasiswa2,
    'MAH003':mahasiswa3
}

print(f"{'KEY':<6} {'Nama':17} {"SKS":<3} {'Beasiswa':<9} {'Lahir':<10}")
print("–"*50)

for mahasiswa in data_mahasiswa:
    KEY = mahasiswa

    NAMA = data_mahasiswa[KEY]['nama']
    NIM = data_mahasiswa[KEY]['nim']
    SKS = data_mahasiswa[KEY]['sks_lulus']
    BEASISWA = data_mahasiswa[KEY]['beasiswa']
    LAHIR = data_mahasiswa[KEY]['lahir'].strftime("%x")

    BEASISWA_TEXT = "Ya" if BEASISWA else "Tidak"

    print(f"{KEY:<6} {NAMA:17} {SKS:<3} {BEASISWA_TEXT:^9} {LAHIR:<10}")
