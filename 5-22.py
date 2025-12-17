import json

product = {}

# read product data from keyboard
product['name'] = input('Enter name of purchased product: ')
product['price'] = float(input('Enter price of purchased product: '))
status_input = input('Paid (yes/no): ').strip().lower()
product['paid'] = True if status_input == 'yes' else False

# save product data to json file



file_name = 'product.json'


with open(file_name,'w',encoding='utf-8') as file:
    json.dump(product, file, indent=4, ensure_ascii=False)


