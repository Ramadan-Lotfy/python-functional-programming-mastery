prices = [100, 200, 300, 400, 500]

DISCOUNT = 0.10

discounted_prices = [int(round(price * (1 - DISCOUNT))) for price in prices]

print(discounted_prices)
