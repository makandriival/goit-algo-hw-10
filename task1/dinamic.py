coins = [50, 25, 10, 5, 2, 14, 3, 1]

def find_min_coins(amount):
    result = {}
    min_coins = {0: 0}
    coin_used = {}

    for a in range(1, amount + 1):
        min_coins[a] = float('inf')

        for coin in coins:
            if coin <= a:
                if min_coins[a - coin] + 1 < min_coins[a]:
                    min_coins[a] = min_coins[a - coin] + 1
                    coin_used[a] = coin
    
    am_copy = amount

    while am_copy > 0:
        curr_used = int(coin_used[am_copy])
        am_copy -= curr_used

        result[curr_used] = result.get(curr_used, 0) + 1
    
    return result

    
if __name__ == "__main__":
    amount = int(input("Enter the amount: "))
    result = find_min_coins(amount)
    print("Minimum coins needed:", result)