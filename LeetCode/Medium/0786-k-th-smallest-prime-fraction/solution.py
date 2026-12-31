class Solution:
    def kthSmallestPrimeFraction(self, arr: list[int], k: int) -> list[int]:
        hashmap = {}
        for i in range(len(arr)):
            for j in range(i, len(arr)):
                hashmap[arr[i]/arr[j]] = [arr[i], arr[j]]

        val = sorted(hashmap.keys())
        return hashmap[val[k - 1]]
