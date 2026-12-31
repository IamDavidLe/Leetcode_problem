import heapq
class Solution:
    def lastStoneWeight(self, stones: list[int]) -> int:
        stones = [-s for s in stones]
        heapq.heapify(stones)
        while len(stones) > 1:
            first_stone = -heapq.heappop(stones)
            second_stone = -heapq.heappop(stones)
            remain = first_stone - second_stone
            if remain != 0 :
                heapq.heappush(stones, -remain)

        return -stones[-1] if stones else 0
