print("Script started") #DEBUG

import requests

def convert_currency(amount, from_currency, to_currency):
    url = f"https://api.frankfurter.app/latest?amount={amount}&from={from_currency.upper()}&to={to_currency.upper()}"
    response = requests.get(url)

    if response.status_code != 200:
        print("Error fetching data:", response.text)
        return None
    
    data = response.json()
    return data["rates"][to_currency.upper()]

def main():
    print("Currency Converter using Frankfurter API")
    amount = float(input("Enter the amount: "))
    from_currency = input("From currency (e.g. USD): ")
    to_currency = input("To currency (e.g. EUR): ")

    result = convert_currency(amount, from_currency, to_currency)

    if result is not None:
        print(f"{amount} {from_currency.upper()} = {result:.2f} {to_currency.upper()}")

if __name__ == "__main__":
    main()