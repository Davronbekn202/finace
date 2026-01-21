import requests
url = "https://cbu.uz/uz/arkhiv-kursov-valyut/json/"
response = requests.get(url)
data = response.json()

id = int(input('Enter id: '))
title = input('Enter Ccy: ').upper()
price = float(input('Enter cost in uzs: '))

payload = {
    'id': id,
    'title': title,
    'price': price
}
data.append(payload)
# response = requests.post(data, json=payload)


print("Server response:")
print(response.json())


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




