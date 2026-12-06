from collections import defaultdict

class Solution:
    def validArrangement(self, pairs: list[list[int]]) -> list[list[int]]:
        graph = defaultdict(list)
        balance = defaultdict(int)

        for start, end in pairs:
            graph[start].append(end)
            balance[start] += 1   # out-degree
            balance[end] -= 1     # in-degree

        # Start of Euler path has one extra outgoing edge
        start_node = pairs[0][0]

        for node in balance:
            if balance[node] == 1:
                start_node = node
                break

        path = []

        def dfs(node):
            while graph[node]:
                next_node = graph[node].pop()
                dfs(next_node)

            # No unused outgoing edge remains from node
            path.append(node)

        dfs(start_node)
        path.reverse()

        return [[path[i], path[i + 1]] for i in range(len(path) - 1)]