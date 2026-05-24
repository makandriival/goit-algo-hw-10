coins = [50, 25, 10, 5, 2, 1]

def find_coins_greedy(amount):
    result = {}
    curr = 0

    for coin in coins:
        how_many = (amount - curr) // coin
        if how_many > 0:
            result[coin] = how_many
            curr += how_many * coin
    return result

if __name__ == "__main__":
    amount = int(input("Enter the amount: "))
    result = find_coins_greedy(amount)
    print("Coins needed:")
    for coin, count in result.items():
        print(f"{coin} cents: {count} coins")
