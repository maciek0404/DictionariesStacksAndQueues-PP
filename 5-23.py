import json

with open("euro.json", "r", encoding="utf-8") as file:
    data = json.load(file)

print(f"{'Date':<15}{'Buying Rate':<15}{'Selling Rate'}")
print("=" * 44)

for rate in data["rates"]:
    date = rate["effectiveDate"]
    buying = rate["bid"]
    selling = rate["ask"]

    print(f"{date:<15}{buying:<15.4f}{selling:.4f}")