import json

FILENAME = "vote.json"

# Próba otwarcia pliku
try:
    with open(FILENAME, "r", encoding="utf-8") as file:
        votes = json.load(file)
except FileNotFoundError:
    # Jeśli plik nie istnieje, ten kod się wykona
    votes = {}

# Głosowanie na osobę
person_name = input("Name of the person you are voting for: ").strip() ## Czyszczenie białych znaków

if person_name in votes:
    votes[person_name] += 1
else:
    votes[person_name] = 1

# Zapisanie danych do pliku json
with open(FILENAME, "w", encoding="utf-8") as file:
    json.dump(votes, file, indent=4, ensure_ascii=False)

print(f"Vote recorded for: {person_name}")