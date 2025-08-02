stock_prices = {
    "AAPL": 180,
    "TSLA": 250,
    "GOOGL": 130,
    "MSFT": 320,
    "AMZN": 140
}

portfolio = {}
total_investment = 0

print("Welcome to the Stock Portfolio Tracker!")
print("Available stocks:", ', '.join(stock_prices.keys()))

while True:
    stock = input("\nEnter a stock symbol to add (or 'done' to finish): ").upper()
    if stock == "DONE":
        break
    if stock not in stock_prices:
        print("Stock not found. Please choose from:", ', '.join(stock_prices.keys()))
        continue
    try:
        qty = int(input(f"Enter quantity for {stock}: "))
        if qty <= 0:
            print("Quantity must be a positive integer.")
            continue
    except ValueError:
        print("Invalid quantity. Please enter a number.")
        continue

    if stock in portfolio:
        portfolio[stock] += qty
    else:
        portfolio[stock] = qty
print("\nYour Portfolio:")
for stock, qty in portfolio.items():
    value = stock_prices[stock] * qty
    print(f"{stock}: {qty} shares x ${stock_prices[stock]} = ${value}")
    total_investment += value

print(f"\nTotal Investment: ${total_investment}")
save = input("\nSave portfolio to file? (y/n): ").lower()
if save == 'y':
    filename = input("Enter filename (with .txt or .csv extension): ")
    with open(filename, 'w') as f:
        f.write("Stock,Quantity,Price,Total Value\n")
        for stock, qty in portfolio.items():
            price = stock_prices[stock]
            value = price * qty
            f.write(f"{stock},{qty},{price},{value}\n")
        f.write(f"\nTotal Investment,,,{total_investment}\n")
    print(f"Portfolio data saved to {filename}.")

