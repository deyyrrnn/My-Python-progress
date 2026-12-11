import time
start_time = time.time()

print("Hello")
print("World")
print("Hello World")

print("Apa kabar semua?")
# Ini adalah comment dan comment tidak akan terbaca saat run
"""ini juga comment 
namun disebut
comment multiline"""
a = 10 #ini sebagai comment juga
print(a)

print(time.time() - start_time, "Detik")

# kita bisa meng-compile python ke
# yang namanya bytecode
# compile command di terminal = python -m py_compile [file name].py
# akan muncul file bernama __pycachce__

# perbedaan compile dan yang interpreted adalah waktu runningnya
# note: compile lebih cepat daripada interpreted