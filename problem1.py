def sum_valid_prices(price_list):
    total = 0
    for price in price_list:
        if price == "Free":
            price = 0.0
        if price != 0:
            if '$' in price:
                price = price.replace('$', '')

        try:
            price = float(price)
        except:
            print(f"Skipping invalid price: {price}")
        else:
            total += price
    return total

raw_prices = ["$12.50", "Free", "error_404", "$5.00", "2.50", "N/A"]
total = sum_valid_prices(raw_prices)
print(f"Total: ${total}")