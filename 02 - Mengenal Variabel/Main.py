# variabel adalah tempat menyimpan data

# a = 10
# diatas artinya adalah angka 10 akan dimasukkan ke variabel a

# variabel = matematika yang di mana seperti
# jika x=2 maka y=x+4
# jadi y=2+4
#       =6
# jadi x : variabel / 2 : value / = : assignment(pencocoklogikan)

# menaruh / assignment nilai
a = 10
x = 5
panjang = 1000

# pemanggilan pertama
print("Nilai a = ", a)
print("Nilai x = ", x)
print("Nilai panjang = ", panjang)

# penamaan
Nilai_y = 15 # saat penamaan yang panjang atau berspasi, wajib menggunakan underscore
juta10 = 10000000 # saat penamaan variabel, tidak diperbolehkan untuk menaruh angka di awal kata
                  # seperti 10_juta / 10juta / etc
                  # jadi hanya bisa di akhir kata
NilaiZ = 18.2 # saat penamaan bebas huruf besar dan kecil asalkan tanpa spasi, jika pakai spasi wajib
              # underscore

# pemanggilan kedua
print("Nilai x = ", x) # varieabel x yang tampil akan mengikuti line sebelumnya
x = 7.5
print("Nilai x = ", x) # bila ada perubahan dengan mengganti value dari variabelnya, maka
                       # value dari line sebelum sebelumnya akan tergantikan dengan yang terbaru


# assignment indirect
# adalah varieabel yang tidak menjadi angka tapi variabel(baru) = variabel(terdahulu)
y = x
print("Nilai y = ", y)
