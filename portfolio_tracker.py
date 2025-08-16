# Hardcoded dictionary with stock prices
stock_prices = {
    "AAPL": 180,
    "TSLA": 250,
    "GOOGL": 135,
    "MSFT": 310,
    "AMZN": 140
}

# Function to calculate total investment
def calculate_investment():
    print("Welcome to the Stock Portfolio Tracker!")
    print("Available stocks:", ', '.join(stock_prices.keys()))

    portfolio = {}
    while True:
        stock = input("Enter stock symbol (or 'done' to finish): ").upper()
        if stock == 'DONE':
            break
        if stock not in stock_prices:
            print("Stock not found. Please enter a valid symbol.")
            continue
        try:
            quantity = int(input(f"Enter quantity for {stock}: "))
            if quantity < 0:
                print("Quantity can't be negative. Try again.")
                continue
        except ValueError:
            print("Invalid quantity. Please enter a number.")
            continue

        portfolio[stock] = portfolio.get(stock, 0) + quantity

    # Calculate total investment
    total_value = 0
    print("\nYour Portfolio Summary:")
    for stock, quantity in portfolio.items():
        price = stock_prices[stock]
        value = price * quantity
        total_value += value
        print(f"{stock}: {quantity} shares × ${price} = ${value}")

    print(f"\n✅ Total Investment Value: ${total_value}")

    # Option to save to file
    save = input("Do you want to save this summary to a file? (yes/no): ").lower()
    if save == 'yes':
        filename = "portfolio_summary.txt"
        with open(filename, "w") as f:
            f.write("Stock Portfolio Summary\n")
            for stock, quantity in portfolio.items():
                price = stock_prices[stock]
                value = price * quantity
                f.write(f"{stock}: {quantity} shares × ${price} = ${value}\n")
            f.write(f"\nTotal Investment Value: ${total_value}\n")
        print(f"📄 Portfolio saved to {filename}")

# Run the function
calculate_investment()
