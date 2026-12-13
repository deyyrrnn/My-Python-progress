# TUGAS
# BUATKAN PROJECT KONVERSI SUHU
#   1. Fahrenheit ke Kelvin
#   2. Kelvin ke Fahrenheit

# DICTIONARY
celcius = float(input("Masukkan suhu dalam celcius: "))
print("suhu adalah ", celcius, "C")



"""
=== FAHRENHEIT - KELVIN ===
"""
print("TUGAS 1")
fahrenheit = ((9/5) * celcius) + 32
fahrenheit = int(fahrenheit)
# Rumus Fahrenheit ke Kelvin : (5/9 * (F − 32)) + 273
kelvin = (5/9 * (fahrenheit - 32)) + 273
print("Suhu konversi fahrenheit ke kelvin adalah ", kelvin, "K")


"""
=== KELVIN - FAHRENHEIT ===
"""
print("TUGAS 2")
kelvin = celcius + 273
# Rumus Kelvin ke Fahrenheit (9/5 * (K - 273,15)) + 32
Fahrenheit = (9/5 * (kelvin - 273)) + 32
print("Suhu konversi fahrenheit ke kelvin adalah ", Fahrenheit, "K")