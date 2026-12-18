# ELIF STATEMENT
""" merupakan singkatan dari else if, dipakai untuk mengecek kondisi tambahan secara berurutan
ketika kondisi if bernilai False. Akan mengevaluasi dari atas ke bawah,
dan begitu ada satu kondisi yang True, bloknya dijalankan lalu sisa elif dan else dilewati
"""

input_nama = str(input("Nama : "))

if input_nama=="dey":                        # Kondisi 1
    print(f"Ohh ternyata kamu {input_nama}") # Aksi True
elif input_nama=="celes":                    # Kondisi 2
    print(f"Hai {input_nama} cantik")        # Aksi True 2
elif input_nama=="emu":
    print(f"Lohh, {input_nama}")             
elif input_nama=="ped":
    print(f"Ehh bang {input_nama}")
else:                                        # Kondisi False
    print("Kamu siapa?")                     # Aksi False


print("End Program")