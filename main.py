import requests

url = "https://cbu.uz/uz/arkhiv-kursov-valyut/json/"
response = requests.get(url)

data = response.json()

pick_up = input("Type Ccy: ").upper()

found = False

for currency in data:
    if currency["Ccy"] == pick_up:
        print(f"Currency: {currency['Ccy']}")
        print(f"Name: {currency['CcyNm_EN']}")
        print(f"Rate (UZS): {currency['Rate']}")
        print(f"Date: {currency['Date']}")
        found = True
        break

if not found:
    print("Currency not found")




