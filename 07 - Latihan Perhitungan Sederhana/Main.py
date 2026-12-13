# Latihan konversi satuan temperatur

# Program konversi Celcius ke satua yang lain

print("\nPROGRAM KONVERSI TEMPERATUR\n")

print("===CELCIUS===")
# Celcius
celcius = float(input("Masukkan suhu dalam celcius: "))
print("suhu adalah ", celcius, "C")

# Reamur
"""
Rumus : (4/5) x Celcius
"""
reamur = (4/5) * celcius
print("suhu dalam reamur adalah", reamur, "R")

# Fahrenheit
"""
Rumus : (9/5) x Celcius
"""
Fahrenheit = ((9/5) * celcius) + 32
# Fahrenheit = int(Fahrenheit)
print("suhu dalam fahrenheit adalah", Fahrenheit, "F")

# Kelvin
"""
Rumus : Celcius + 273.15
"""
kelvin = celcius + 273.15
print("suhu dalam kelvin adalah", kelvin, "K")