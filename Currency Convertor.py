RATES={
    "USD": 1.0,           # United States Dollar
    "EUR": 0.8773,        # Euro
    "GBP": 0.7565,        # British Pound
    "INR": 94.62,         # Indian Rupee
    "JPY": 162.41,        # Japanese Yen
    "CAD": 1.4229,        # Canadian Dollar
    "AUS": 1.4502,        # Australian Dollar
    "CHF": 0.8089,       # Swiss Franc
    "CNY": 6.7915,       # Chinese Yuan
    "SGD": 1.2950,       # Singapore Dollar
}
def convert(amount, from_currency, to_currency):
    from_currency = from_currency.upper()
    to_currency = to_currency.upper()

    if from_currency not in RATES or to_currency not in RATES:
        print("Currency not supported.")
        return None

    # Convert from_currency -> USD -> to_currency
    amount_in_usd = amount / RATES[from_currency]
    result = amount_in_usd * RATES[to_currency]
    return round(result, 2)


if __name__ == "__main__":
    print("Supported currencies:", ", ".join(RATES.keys()))
    amount = float(input("Enter amount: "))
    from_curr = input("From currency: ")
    to_curr = input("To currency: ")

    result = convert(amount, from_curr, to_curr)
    if result is not None:
        print(f"{amount} {from_curr.upper()} = {result} {to_curr.upper()}")