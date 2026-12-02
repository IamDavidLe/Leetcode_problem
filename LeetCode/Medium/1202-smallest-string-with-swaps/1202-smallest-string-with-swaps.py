class Solution:
    def smallestStringWithSwaps(self, s: str, pairs: list[list[int]]) -> str:
        graph = defaultdict(list)
        visited = set()
        res = list(s)

        for pair in pairs:
            a, b = pair
            graph[a].append(b)
            graph[b].append(a)

        def dfs(index, component):
            visited.add(index)
            component.append(index)

            for neighbor in graph[index]:
                if neighbor not in visited:
                    dfs(neighbor, component)

        
        for i in range(len(s)):
            if i not in visited:
                component = []
                dfs(i, component)

                component.sort() # sort the pair first, if we put component outside the for loop, its gonna lose the pair order
                chars = sorted([s[j] for j in component])

                for index, char in zip(component, chars):
                    res[index] = char
        
        return ''.join(res)

            

