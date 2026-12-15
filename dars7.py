import requests
url = "https://open.er-api." + "com" + "/v6/latest/USD"
javob = requests.get(url).json()
von = javob ["rates"]["KRW"]
som = javob ["rates"]["UZS"]
print(f"jonli kurs: 1USD = {von}KRW")
print(f"jonli kurs: 1USD = {som:,.0f}UZS")