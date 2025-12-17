person = {
   "name": "Marek",
   "surname": "Banach",
   "age": 25,
   "hobby": ["swimming","excursions"],
   "married": True,
   "phone":{"landline":"123444321","mobile":"777888999"}
}

print(person["name"])
print(person["hobby"])

for key,vaule in person.items():
    print(f'{key} : {vaule}')

person["surname"] = "Nowak"

person["married"] = not person["married"]

print(person["married"])

person["gender"] = "Man"

person["hobby"].append("Bike")

person["phone"]["work"] = "313131444"



print("\n" "Updated" "\n")

for key,vaule in person.items():
    print(f'{key} : {vaule}')
