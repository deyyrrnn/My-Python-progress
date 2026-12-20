# Continue, pass, and break

# pass -> berfungsi sebagai dummy, tidak akan dieksekusi

# life = 3

# while life >= 0:
#     print(f"Your life remain : {life}")
#     life -= 1
#     if life == 1:
#         print(f"You are wounded, life remaining : {life}")
#         pass # syntax tidak akan di eksekusi
#     elif life == 0:
#         print(f"You are dead")

# Continue -> 


# life = 5

# while life >= 0:
#     print(f"Your life remain : {life}") # aksi 1
#     life -= 1
#     if life == 1:
#         print(f"You are wounded, life remaining : {life}")
#         continue # akan membuat loop pada aksi 2 meloncat kembali ke aksi 1
#         print("Get your heal") # aksi 2
#     if life == 0:
#         print(f"You are dead")


# Break

life = 5

while life >= 0:
    print(f"Your life remain : {life}")
    life -= 1

    if life == 1:
        print(f"You are wounded, life remaining : {life}")
        print("Get your heal")
        break

    if life == 0:
        print(f"You are dead")

print("End Program")