# Date and Time (Latihan)

import datetime



hari_ini = datetime.date.today()
print(hari_ini)
print(f"Hari ini adalah hari = {hari_ini:%A}") # kode [%A] menampilkan nama hari lengkap dalam bahasa Inggris 

ttl = datetime.date(2005,2,23)
print(ttl)
print(f"Hari itu adalah hari = {ttl:%A}")

## KALKULATOR UMUR
print("\n", 5*"–"+"KALKULATOR UMUR"+"–"*5)
## INPUT
print("Silahkan masukkan tanggal,\nbulan, dan tahun lahir anda\n")
tanggal = int(input("Tanggal \t : "))
bulan = int(input("Bulan \t\t : "))
tahun = int(input("Tahun \t\t : "))

## DICTIONARY
tanggal_lahir = datetime.date(tahun,bulan,tanggal)
hari_ini = datetime.date.today()

## LOGIKA
umur_hari = hari_ini - tanggal_lahir
# .days mengambil nilai angka bulat total selisih hari dari hari_ini - tanggal_lahir
# Membagi bulat (//) total selisih hari dengan 365 untuk mendapatkan umur tahun utuh
umur_tahun = umur_hari.days // 365
# Mengambil sisa hari setelah dibagi 365 (%), lalu dibagi bulat (//) 30 untuk estimasi sisa bulan
umur_sisa_bulan = (umur_hari.days % 365) // 30
# List hari wajib urut dari Senin (indeks 0) sampai Minggu (indeks 6)
daftar_hari = [
    "Senin", "Selasa", "Rabu",
    "Kamis", "Jumat", "Sabtu",
    "Minggu"
    ]
# .weekday() mengkonversi hari menjadi angka indeks 0(monday) - 6(sunday) (misal 15-10-2002 -> 1),
# lalu dipakai mengambil indeks list ("Selasa")
nama_hari = daftar_hari[
    tanggal_lahir.weekday()
    ]

## OUTPUT
print(f"hari ini tanggal : {hari_ini}")
print(f"hari dan tanggal lahir anda adalah {nama_hari}, {tanggal_lahir:%d-%m-%Y}")
print(f"umur anda hari ini adalah {umur_tahun} tahun dan {umur_sisa_bulan} bulan")
