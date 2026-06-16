import csv

stock_prices = {
    "AAPL": 180,
    "TSLA": 250,
    "GOOG": 150,
    "MSFT": 300,
    "AMZN": 200
}

portfolio = {}
total_value = 0

print("=" * 50)
print("📈 STOCK PORTFOLIO TRACKER")
print("=" * 50)

while True:

    print("\nAvailable Stocks:")
    for stock, price in stock_prices.items():
        print(f"{stock} : ${price}")

    stock = input("\nEnter Stock Symbol (or EXIT): ").upper()

    if stock == "EXIT":
        break

    if stock not in stock_prices:
        print("Invalid Stock Symbol")
        continue

    try:
        quantity = int(input("Enter Quantity: "))
    except ValueError:
        print("Quantity must be a number.")
        continue

    portfolio[stock] = portfolio.get(stock, 0) + quantity

print("\nPortfolio Summary")
print("-" * 50)

for stock, quantity in portfolio.items():
    value = stock_prices[stock] * quantity
    total_value += value

    print(
        f"{stock:<10} Qty:{quantity:<5} "
        f"Price:${stock_prices[stock]:<5} "
        f"Value:${value}"
    )

print("\nTotal Investment Value = $", total_value)

with open("portfolio.csv", "w", newline="") as file:
    writer = csv.writer(file)

    writer.writerow(["Stock", "Quantity", "Price", "Value"])

    for stock, quantity in portfolio.items():
        value = stock_prices[stock] * quantity
        writer.writerow(
            [stock, quantity, stock_prices[stock], value]
        )

    writer.writerow([])
    writer.writerow(["Total", "", "", total_value])

print("\n✅ Portfolio saved as portfolio.csv")