
class Solution:
    def friendRequests(self, n: int, restrictions: list[list[int]], requests: list[list[int]]) -> list[bool]:

        parent = list(range(n))
        size = [1] * n

        def find(x):
            if parent[x] != x:
                parent[x] = find(parent[x])
            return parent[x]

        ans = []

        for u, v in requests:
            ru = find(u)
            rv = find(v)

            if ru == rv:
                ans.append(True)
                continue

            possible = True

            for a, b in restrictions:
                ra = find(a)
                rb = find(b)

                if (ra == ru and rb == rv) or (ra == rv and rb == ru):
                    possible = False
                    break

            if possible:
                if size[ru] < size[rv]:
                    ru, rv = rv, ru

                parent[rv] = ru
                size[ru] += size[rv]

                ans.append(True)
            else:
                ans.append(False)

        return ans
