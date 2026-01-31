Stock Portfolio Tracker (Python)
📌 Goal

Build a simple stock tracker that calculates total investment value based on manually defined stock prices and user input quantities.

🧠 Requirements Matched (verified)

✅ Console-based (no GUI)

✅ User inputs stock names & quantities

✅ Uses hardcoded dictionary for prices

✅ Uses dictionary, input/output, arithmetic

✅ Optional file saving → NOT used (kept simple)

🧾 Python Code (save as task2_stock_tracker.py)
# Task 2: Stock Portfolio Tracker

# Hardcoded stock prices
stock_prices = {
    "AAPL": 180,
    "TSLA": 250,
    "GOOGL": 140,
    "AMZN": 130
}

total_investment = 0

print("📈 Stock Portfolio Tracker")
print("Available stocks and prices:")
for stock, price in stock_prices.items():
    print(f"{stock}: ${price}")

print("\nEnter stock details (type 'done' to finish)\n")

while True:
    stock_name = input("Enter stock name: ").upper()

    if stock_name == "DONE":
        break

    if stock_name not in stock_prices:
        print("❌ Stock not available.\n")
        continue

    try:
        quantity = int(input("Enter quantity: "))
        if quantity < 0:
            print("❌ Quantity cannot be negative.\n")
            continue
    except ValueError:
        print("❌ Please enter a valid number.\n")
        continue

    investment = stock_prices[stock_name] * quantity
    total_investment += investment

    print(f"✅ Added {stock_name} worth ${investment}\n")

print("💰 Total Investment Value: $", total_investment)

▶️ How to Run
python task2_stock_tracker.py


or (macOS/Linux)

python3 task2_stock_tracker.py

🧪 Sample Output
📈 Stock Portfolio Tracker
Available stocks and prices:
AAPL: $180
TSLA: $250
GOOGL: $140
AMZN: $130

Enter stock details (type 'done' to finish)

Enter stock name: AAPL
Enter quantity: 2
✅ Added AAPL worth $360

Enter stock name: TSLA
Enter quantity: 1
✅ Added TSLA worth $250

Enter stock name: done
💰 Total Investment Value: $ 610
