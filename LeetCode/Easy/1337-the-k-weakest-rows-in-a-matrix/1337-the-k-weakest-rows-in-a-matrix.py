class Solution:
    def kWeakestRows(self, mat: list[list[int]], k: int) -> list[int]:
        count = {}
        for i in range(len(mat)):
            count[i] = sum(mat[i])

        heap = [(f, index) for index, f in count.items()]
        heapq.heapify(heap)
        
        res = []
        for i in range(k):
            freq, index = heapq.heappop(heap)
            res.append(index)
        
        return res