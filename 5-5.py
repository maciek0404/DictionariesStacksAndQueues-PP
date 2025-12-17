paragraph = "cat dog mouse cat rat cat mouse"

# dzielenie tekst na słowa
words = paragraph.split()

# słownik do zliczania słów
counts = {}

for word in words:
    if word in counts:
        counts[word] += 1
    else:
        counts[word] = 1

for word, count in counts.items():
    print(f"{word}: {count}")
