countries = [
{"name":"Poland", "population":38000000},
{"name":"Germany", "population":84000000},
{"name":"Czech Republic", "population":11000000},
{"name":"Slovakia", "population":5500000},
{"name":"Ukraine", "population":39000000},
{"name":"Lithuania", "population":3000000}
]

for country in countries:
    for key,value in country.items():
        print(f'{key} : {value}')




