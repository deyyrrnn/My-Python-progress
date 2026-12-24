# Copy Dictionary

member_404 = {
    '001':'Deyrn',
    '002':'Celeste',
    '003':'Naoko',
    '004':'Emunisasi',
    '005':'Sawada'
}

tomodachi = member_404.copy()

print(f"member 404 = {member_404}\n")
print(f"tomodachi = {tomodachi}\n")

member_404['002'] = "Cewemles"
print(f"member 404 = {member_404}\n")
print(f"tomodachi = {tomodachi}\n")


# POP Dictionary -> POP berdasarkan key
data001 = tomodachi.pop('001')
print(f"data 001 = {data001}")
print(f"tomodachi = {tomodachi}\n")


# POPITEM Dictionary -> POP berdasarkan data terakhir
datalast = tomodachi.popitem()
print(f"data Last = {datalast}")
print(f"tomodachi = {tomodachi}\n")