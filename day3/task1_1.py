prices = [120, 450, 89, 230, 999, 75, 310, 540, 199, 650]
avg = sum(prices) / len(prices)

above_avg = [p for p in prices if p > avg]
print("Average:", avg)
print("Above average:", above_avg)
