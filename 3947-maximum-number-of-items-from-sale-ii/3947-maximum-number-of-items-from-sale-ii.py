
from typing import List

class Solution:
    def maximumSaleItems(self, items: List[List[int]], budget: int) -> int:
        n = len(items)

        freq = [0] * (n + 1)

        for f, p in items:
            freq[f] += 1

        cnt = [0] * (n + 1)

        for i in range(1, n + 1):
            for j in range(i, n + 1, i):
                cnt[i] += freq[j]

        min_price = min(p for f, p in items)

        arr = []

        for f, p in items:
            bonus = cnt[f] - 1

            if bonus > 0 and p < 2 * min_price:
                arr.append((p, bonus))

        arr.sort()

        total_cost = 0
        total_bonus = 0

        for price, bonus in arr:
            buy = min(bonus, (budget - total_cost) // price)

            total_cost += buy * price
            total_bonus += buy

        remaining = budget - total_cost

        ans = 2 * total_bonus + remaining // min_price

        return ans
