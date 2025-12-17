import json

film = {
    "title": "Spider-Man",
    "genre": "Sci-Fi",
    "director": "Sam Raimi",
    "production": "USA",
    "main character": "Peter Parker"
}

file_name = 'favorite.json'

with open(file_name,'w') as file:
    json.dump(film, file, indent=4)

print("Data has been written to", file_name)