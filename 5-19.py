import json

def load_data(filename):
    try:
        with open(filename, 'r', encoding='utf-8') as file:
            data = json.load(file)
            return data.get("reservations", []) 
    except FileNotFoundError:
        print("Błąd: Nie znaleziono pliku.")
        return []

def count_rooms(reservations):
    return len(reservations)

def count_paid_reservations(reservations):
    return sum(1 for r in reservations if r["paid"] is True)

def count_unpaid_reservations(reservations):
    return sum(1 for r in reservations if r["paid"] is False)

def total_paid_value(reservations):
    return sum(r["nights"] * r["price_per_night"] for r in reservations if r["paid"] is True)

def total_unpaid_value(reservations):
    return sum(r["nights"] * r["price_per_night"] for r in reservations if r["paid"] is False)

def display_summary(reservations):
    print("Hotel reservations summary:\n")
    print(f"Number of rooms: {count_rooms(reservations)}")
    print(f"Paid reservations: {count_paid_reservations(reservations)}")
    print(f"Unpaid reservations: {count_unpaid_reservations(reservations)}")
    print(f"Total value of paid reservations: {total_paid_value(reservations):.2f}")
    print(f"Total value of unpaid reservations: {total_unpaid_value(reservations):.2f}")

def main():
    reservations_list = load_data("reservations.json")
    
    if reservations_list:
        display_summary(reservations_list)
    else:
        print("Brak danych do wyświetlenia.")

main()