def percent_change(old:float, new:float) -> float:
    """Returns the percent_change"""
    if old<=0:
        raise ValueError("Price must be positive")
    return (new-old)/old*100

def describe_change(symbol: str, old: float, new: float) -> str:
    """Returns the described change"""
    pc = percent_change(old,new)
    if pc>0:
        return f"{symbol} up {pc:.2f}%"
    else:
        return f"{symbol} down {abs(pc):.2f}%"

# def main() -> None:
#     stocks = [("TCS", 4000, 4100), ("INFY", 2000, 1950), ("WIPRO", 500, 520), ("BADCO", 0, 100)]
#     for name,old,new in stocks:
#         try:
#             print(describe_change(name,old,new))
#         except ValueError as error:
#             print(f"Skipped: {error}")


class Stock:
    def __init__(self, symbol: str, old_price: float, new_price: float) -> None:
        self.symbol = symbol
        self.old_price = old_price
        self.new_price = new_price

    def change(self) -> float:
        return percent_change(self.old_price, self.new_price)

    def describe(self) -> str:
        return describe_change(self.symbol, self.old_price, self.new_price)

    
def main() -> None:
    stocks = [Stock("TCS", 4000, 4100), Stock("INFY", 2000, 1950), Stock("WIPRO", 500, 520), Stock("BADCO", 0, 100)]
    for stock in stocks:
        try:
            print(stock.describe())
        except ValueError as error:
            print(f"Skipped {stock.symbol}: {error}")

