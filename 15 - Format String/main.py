# Format String

## dasar penyisipan variabel fstring
# String
nama = "Deyrn"
format_str = f"Hello {nama}"
print(format_str)

# boolean
boolean = True
format_str = f"Boolean = {boolean}"
print(format_str)

# angka
angka = 2005.5
format_str = f"angka = {angka}"
print(format_str)

## Pemformatan bilangan bulat dan pemisah ribuan
# Bilangan Bulat
angka = 15
format_str = f"bilangan bulat = {angka:d}" # Kode (d) memaksa nilai ditampilkan sebagai bilangan bulat (akan error jika diisi float)
print(format_str)

# Bilangan ribuan hingga jutaan
angka = 2000
format_str = f"bilangan ribuan = {angka:,}" # Tanda koma (,) otomatis menyisipkan pemisah ribuan tiap 3 digit.
print(format_str)

angka = 2000000
format_str = f"bilangan jutaan = {angka:,}"
print(format_str)

## Bilangan desimal dan Leading Zero
# Bilangan desimal
angka = 2005.54321
format_str = f"bilangan desimal = {angka:.3f}" # Kode (.3f) membulatkan dan menampilkan tepat 3 angka di belakang koma (f = fixed-point).
print(format_str)

# leading zero
angka = 2005.54321
format_str = f"bilangan desimal = {angka:010.3f}"
"""{angka:010.3f} -> Gabungan tiga aturan sekaligus:
	• 0 → Isi ruang kosong di depan dengan angka nol (leading zero).
	• 10 → Total lebar seluruh karakter harus 10 karakter (termasuk titik desimal).
	• .3f → 3 angka di belakang koma."""
print(format_str)

# menampilkan tanda + -
angka_minus = -10
angka_plus = 10
format_minus = f"minus = {angka_minus}"
format_plus = f"minus = {angka_plus}"

print(format_minus)
print(format_plus)

## Persentase dan operasi aritmatika
# memformat persen
persentase = 0.45
format_persen = f"persentase = {persentase:.1%}" 
# Kode (%) otomatis mengalikan nilai dengan 100 dan menambahkan simbol %, sementara .1 membatasi 1 angka di belakang koma. Untuk 0.45
print(format_persen)

# melakukan operasi aritmatika di dalam placeholder
harga = 10000
jumlah = 5

format_str = f"total harga = {harga*jumlah:,}"
"""Di dalam kurung kurawal {...},
Python bisa langsung menghitung ekspresi (10000 * 5 = 50000)
lalu langsung menerapkan format pemisah ribuan (,)"""
print(format_str)

# format angka lain (binary, octal, hexadecimal)

angka = 255
format_binary = f"binary = {bin(angka)}"
format_octal = f"\noctal = {oct(angka)}"
format_hexadecimal = f"\nhex = {hex(angka)}"

print(
    format_binary
    + format_octal
    + format_hexadecimal
)
"""Tanpa fungsi bin()/oct()/hex(), juga bisa langsung pakai format specifier
{angka:b}, {angka:o}, atau {angka:x} jadi hasilnya tanpa awalan 0b/0o/0x."""