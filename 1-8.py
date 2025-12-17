price_list = {
   'T-shirt': 19.99,
   'Jeans': 49.99,
   'Jacket': 89.99,
   'Sneakers': 59.99,
   'Hat': 15.99
}

for key,value in price_list.items():
    print(f'{key} : {value}')

print("\n")

total_value = sum(price_list.values())
print(round(total_value,2))

print("\n")

for key,value in price_list.items():
    value= value - value * 0.1
    value = round(value,2)
    price_list[key] = value

for key,value in price_list.items():
    print(f'{key} : {value}')

print("\n")

reduced_total_value = sum(price_list.values())
print(round(reduced_total_value,2))


