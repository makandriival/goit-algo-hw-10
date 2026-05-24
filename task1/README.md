### 1. Greedy (`main.py`)

Iterates through coins in descending order and takes as many of the largest coin as possible before moving to the next smaller one.

```python
for coin in coins:          # coins sorted largest → smallest
    how_many = remaining // coin
    result[coin] = how_many
    remaining -= how_many * coin
```

- **Time complexity:** O(n) — single pass over the coin list
- **Space complexity:** O(n)

### 2. Dynamic Programming (`dinamic.py`)

Builds a table `min_coins[a]` = minimum coins needed for every amount from 0 to `amount`, then traces back which coins were used.

```python
for a in range(1, amount + 1):
    for coin in coins:
        if min_coins[a - coin] + 1 < min_coins[a]:
            min_coins[a] = min_coins[a - coin] + 1
            coin_used[a] = coin
```

- **Time complexity:** O(amount × n) — nested loop over all sub-amounts and all coins
- **Space complexity:** O(amount)

---

## Comparison

| Property | Greedy | Dynamic Programming |
|---|---|---|
| Time complexity | O(n) | O(amount × n) |
| Space complexity | O(n) | O(amount) |
| Always optimal? | **No** | **Yes** |
| Works with any coin set? | No | Yes |
| Implementation complexity | Simple | Moderate |

### When Greedy Fails

With coin denominations `[4, 3, 1]` and amount `6`:
- **Greedy** picks 4 + 1 + 1 = **3 coins**
- **DP** picks 3 + 3 = **2 coins** ✓

Greedy works correctly only for *canonical* coin systems (like standard currency: 50, 25, 10, 5, 2, 1), where each denomination is a multiple or near-multiple of smaller ones.

---

## Conclusion

The **greedy algorithm** is extremely fast and sufficient for standard currency denominations, but it is **not universally correct** — it can produce a suboptimal result for arbitrary coin sets.

The **dynamic programming algorithm** is always optimal and handles any coin set, at the cost of higher time and space usage proportional to the target amount.

**Choose greedy** when the coin system is canonical and performance matters.  
**Choose DP** when correctness is required for arbitrary denominations.
