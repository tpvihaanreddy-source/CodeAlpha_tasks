prices = {
    "AAPL": 180,
    "TSLA": 250,
    "GOOGL": 140,
    "MSFT": 420,
    "AMZN": 190
}

portfolio = []
total_investment = 0

print("Stock Portfolio Tracker")
print("Available stocks:", ", ".join(prices))

while True:
    stock = input("\nEnter a stock name (or 'done' to finish): ").upper().strip()

    if stock == "DONE":
        break

    if stock not in prices:
        print("That stock is not in the available list.")
        continue

    try:
        quantity = int(input("Enter quantity: "))
        if quantity <= 0:
            print("Quantity must be greater than zero.")
            continue
    except ValueError:
        print("Please enter a valid whole number.")
        continue

    value = prices[stock] * quantity
    total_investment += value
    portfolio.append((stock, quantity, prices[stock], value))
    print(f"{stock}: {quantity} shares = ${value:.2f}")

print("\nPortfolio Summary")
print("-" * 45)

for stock, quantity, price, value in portfolio:
    print(f"{stock}: {quantity} x ${price} = ${value:.2f}")

print("-" * 45)
print(f"Total investment: ${total_investment:.2f}")

save = input("\nSave this summary to portfolio.txt? (yes/no): ").lower().strip()

if save == "yes":
    with open("portfolio.txt", "w", encoding="utf-8") as file:
        file.write("Stock Portfolio Summary\n")
        for stock, quantity, price, value in portfolio:
            file.write(f"{stock}: {quantity} x ${price} = ${value:.2f}\n")
        file.write(f"Total investment: ${total_investment:.2f}\n")
    print("Summary saved to portfolio.txt.")
