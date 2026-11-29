class Solution:
    def friendRequests(self, n: int, restrictions: list[list[int]], requests: list[list[int]]) -> list[bool]:

        parent = list(range(n))
        size = [1] * n

        def find(x):
            if parent[x] != x:
                parent[x] = find(parent[x])
            return parent[x]

        def union(x, y):
            px = find(x)
            py = find(y)

            if px == py:
                return

            if size[px] < size[py]:
                px, py = py, px

            parent[py] = px
            size[px] += size[py]

        res = []

        for u, v in requests:
            pu = find(u)
            pv = find(v)

            if pu == pv:
                res.append(True)
                continue

            valid = True

            for x, y in restrictions:
                px = find(x)
                py = find(y)

                if ((px == pu and py == pv) or
                    (px == pv and py == pu)):

                    valid = False
                    break

            if valid:
                union(u, v)

            res.append(valid)

        return res