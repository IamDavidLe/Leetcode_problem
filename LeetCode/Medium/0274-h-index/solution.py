class Solution:
    def hIndex(self, citations: list[int]) -> int:
        citations = sorted(citations)
        n = len(citations)
        l, r = 0, n - 1
        while l <= r:
            mid = (l + r) // 2
            if citations[mid] >= n - mid:
                r = mid - 1
            else:
                l = mid + 1
        
        return n - l
