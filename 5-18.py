import json

with open('dogs.json', 'r', encoding='utf-8') as file:
    data = json.load(file)

for dogs in data:
    for key, value in dogs.items():
        if dogs["age"]< 5:
            print (f'{key} : {value}')
