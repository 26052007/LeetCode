from collections import defaultdict


class Solution:
    def smallestStringWithSwaps(self, s: str, pairs: list[list[int]]) -> str:
        p = list(range(len(s)))

        def find(x):
            if p[x] != x:
                p[x] = find(p[x])
            return p[x]

        def union(x, y):
            rx, ry = find(x), find(y)
            if rx != ry:
                p[rx] = ry

        for a, b in pairs:
            union(a, b)

        groups = defaultdict(list)
        for i, ch in enumerate(s):
            groups[find(i)].append(ch)

        for r in groups:
            groups[r].sort(reverse=True)

        res = []
        for i in range(len(s)):
            res.append(groups[find(i)].pop())

        return "".join(res)