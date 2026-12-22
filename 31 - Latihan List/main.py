## LATIHAN LIST // program list buku

# List Kosong untuk data buku
list_buku = []

# Program
while True:
    # INPUT
    print("\n" + 10*"="+"DATA BUKU")
    judul = input("Judul Buku\t: ")
    penulis = input("Nama Penulis\t: ")

    # Logika // Setiap input akan membuat nested list
    buku_baru = [judul, penulis]
    list_buku.append(buku_baru)

    # OUTPUT // enumerate() menampilkan nomor urut [index] dan datanya [buku] dari nested [list buku].
    print("\n"+ 10*"=" + "LIST BUKU")
    for index,buku in enumerate(list_buku):
        print(f"{index+1}  |  {buku[0]} | {buku[1]}")

    # CONTINUE OR BREAK
    print("\n"+ 20*"=")
    isLanjut = input("Apakah dilanjutkan? (y/n)\n= ")
    if isLanjut == "y":
        continue
    elif isLanjut == "n":
        break

print("END PROGRAM")