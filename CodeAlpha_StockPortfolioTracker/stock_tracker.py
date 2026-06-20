# Stock Portfolio Tracker

stocks = {
    "AAPL": 180,
    "TSLA": 250,
    "GOOG": 150,
    "MSFT": 200
}

total_investment = 0

print("Available Stocks:")
for stock, price in stocks.items():
    print(stock, ":", price)

n = int(input("Enter number of stocks you want to buy: "))

for i in range(n):
    stock_name = input("Enter stock name: ").upper()
    quantity = int(input("Enter quantity: "))

    if stock_name in stocks:
        investment = stocks[stock_name] * quantity
        total_investment += investment
        print("Investment in", stock_name, "=", investment)
    else:
        print("Stock not found!")

print("\nTotal Investment Value =", total_investment)

# Save result to a text file
file = open("portfolio.txt", "w")
file.write("Total Investment Value = " + str(total_investment))
file.close()

print("Result saved in portfolio.txt")