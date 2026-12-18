# IF dan ELSE Statement
"""IF ELSE adalah pemrograman dengan alur yang bercabang,
percabangan logika tersebut menjalankan blok kode tertentu jika kondisi bernilai True,
dan blok alternatif jika bernilai False
"""


input_nama = str(input("sebutkan namamu : "))

# rumus program IF [if kondisi: aksi]

# 1. Program IF inline
if input_nama == "dey": print("Ohh ternyata kamu")
    
# 2. Program IF indentation
if input_nama =="celes":
    print("Ohh ternyata kamu")
    print("tapi apa iya kamu celes?")
print(f"Terima Kasih {input_nama}") # End Program

# 3. ELSE STATEMENT
if input_nama=="celes":
    print("Ohh, kamu celesss")
    print(f"Terima Kasih {input_nama}")
else:
    print("kamu siapa?")
print("End Program")