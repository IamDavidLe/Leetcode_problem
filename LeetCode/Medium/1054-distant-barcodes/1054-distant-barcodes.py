class Solution:
    def rearrangeBarcodes(self, barcodes: list[int]) -> list[int]:
        freq = Counter(barcodes)

        heap = [(-f, num) for num, f in freq.items()]
        heapq.heapify(heap)
        res = []
        prev = None

        while heap:
            count, num = heapq.heappop(heap)
            res.append(num)

            if prev:
                heapq.heappush(heap, prev)
                prev = None
            count += 1 # reduce the freq by 1

            if count < 0:
                prev = (count, num)
        
        return res
