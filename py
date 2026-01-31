# Task 2: Stock Portfolio Tracker

# Predefined stock prices
stock_prices = {
    "AAPL": 180,
    "TSLA": 250,
    "GOOGL": 140,
    "AMZN": 130
}

total_value = 0

print("📈 Stock Portfolio Tracker")
print("Available Stocks:")
for stock, price in stock_prices.items():
    print(f"{stock} : ${price}")

print("\nEnter stock details (type 'done' to finish)\n")

while True:
    stock_name = input("Enter stock name: ").upper()

    if stock_name == "DONE":
        break

    if stock_name not in stock_prices:
        print("❌ Stock not found\n")
        continue

    try:
        quantity = int(input("Enter quantity: "))
        if quantity < 0:
            print("❌ Quantity must be positive\n")
            continue
    except ValueError:
        print("❌ Enter a valid number\n")
        continue

    investment = stock_prices[stock_name] * quantity
    total_value += investment

    print(f"✅ Added {stock_name} worth ${investment}\n")

print("💰 Total Portfolio Value: $", total_value)
