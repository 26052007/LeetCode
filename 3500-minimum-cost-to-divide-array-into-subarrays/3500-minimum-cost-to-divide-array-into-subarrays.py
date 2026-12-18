from collections import deque
from typing import List


class Solution:
    def minimumCost(self, nums: List[int], cost: List[int], k: int) -> int:
        n = len(nums)
        pn = [0] * (n + 1)
        pc = [0] * (n + 1)
        for i in range(n):
            pn[i + 1] = pn[i] + nums[i]
            pc[i + 1] = pc[i] + cost[i]

        total_cost = pc[n]
        hull = deque([(0, 0)])
        ans = 0

        for r in range(1, n + 1):
            x = pn[r] + k
            while len(hull) >= 2 and hull[1][0] * x + hull[1][1] <= hull[0][0] * x + hull[0][1]:
                hull.popleft()
            m, b = hull[0]
            dp_r = pn[r] * pc[r] + k * total_cost + m * x + b
            ans = dp_r
            nm, nb = -pc[r], dp_r
            while len(hull) >= 2:
                m1, b1 = hull[-2]
                m2, b2 = hull[-1]
                if (nb - b2) * (m1 - m2) <= (b2 - b1) * (m2 - nm):
                    hull.pop()
                else:
                    break
            hull.append((nm, nb))

        return ans
