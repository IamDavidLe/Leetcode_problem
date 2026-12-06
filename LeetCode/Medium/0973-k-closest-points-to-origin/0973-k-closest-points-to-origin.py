class Solution:
    def kClosest(self, points: list[list[int]], k: int) -> list[list[int]]:
        points.sort(key = lambda x : (x[1]) ** 2 + (x[0]) ** 2, reverse = True)
        res = []
        for i in range(k):
            location = points.pop()
            res.append(location)
        
        return res
