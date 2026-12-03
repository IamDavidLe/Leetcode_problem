
from collections import defaultdict, deque

class Solution:
    def sortItems(self, n: int, m: int, group: list[int],
                  beforeItems: list[list[int]]) -> list[int]:

        # 1. Assign individual groups
        for i in range(n):
            if group[i] == -1:
                group[i] = m
                m += 1

        # 2. Build two graphs
        item_graph = defaultdict(list)
        group_graph = defaultdict(list)

        item_indegree = [0] * n
        group_indegree = [0] * m

        for i in range(n):
            for prev in beforeItems[i]:
                item_graph[prev].append(i)
                item_indegree[i] += 1

                if group[prev] != group[i]:
                    group_graph[group[prev]].append(group[i])
                    group_indegree[group[i]] += 1

        # 3. Topological Sort
        def topo_sort(graph, indegree, size):
            queue = deque(
                i for i in range(size)
                if indegree[i] == 0
            )

            order = []

            while queue:
                node = queue.popleft()
                order.append(node)

                for neighbor in graph[node]:
                    indegree[neighbor] -= 1

                    if indegree[neighbor] == 0:
                        queue.append(neighbor)

            return order if len(order) == size else []

        item_order = topo_sort(
            item_graph, item_indegree, n
        )

        group_order = topo_sort(
            group_graph, group_indegree, m
        )

        if not item_order or not group_order:
            return []

        # 4. Group items
        grouped_items = defaultdict(list)

        for item in item_order:
            grouped_items[group[item]].append(item)

        # 5. Combine results
        res = []

        for g in group_order:
            res.extend(grouped_items[g])

        return res
