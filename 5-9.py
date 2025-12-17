import csv

# Słownik: Klucz (litera) -> Nazwa województwa
provinces = {}

# 1. Wczytanie województw
with open("province.csv", newline="", encoding="utf-8") as file:
    reader = csv.reader(file)
    
    # POMIJAMY PIERWSZĄ LINIĘ (NAGŁÓWEK "Letter,Name")
    next(reader) 

    for row in reader:
        if len(row) >= 2:
            code = row[0]   # Np. 'D'
            name = row[1]   # Np. 'Dolnośląskie'
            provinces[code] = name

# Słownik do zliczania
counts = {}

# 2. Wczytanie pojazdów i zliczanie
with open("vehicle.txt", encoding="utf-8") as file:
    for line in file:
        plate = line.strip()
        if not plate: continue
        
        # POPRAWKA: Bierzemy tylko PIERWSZĄ literę (indeks 0), a nie dwie
        prefix = plate[0].upper()

        if prefix in provinces:
            province_name = provinces[prefix]
            counts[province_name] = counts.get(province_name, 0) + 1

# 3. Wyświetlenie wyników
print("\n--- Zliczone pojazdy wg województw ---")
if not counts:
    print("Brak wyników.")
else:
    for province, count in counts.items():
        print(f"{province}: {count}")