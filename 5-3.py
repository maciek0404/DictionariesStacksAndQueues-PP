translations = {
   'computer': 'komputer',
   'mouse': 'myszka',
   'keyboard': 'klawiatura',
   'printer': 'drukarka'
}

a = input('Podaj słowo w języku angielskim: ').lower()

if a in translations:
    print("Tłumaczenie: " ,translations[a])
else:
    print("Brak tłumaczenia dla podanego słowa.")
