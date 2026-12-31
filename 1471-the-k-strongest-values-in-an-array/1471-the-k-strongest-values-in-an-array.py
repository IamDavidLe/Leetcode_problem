class Solution:
    def getStrongest(self, arr: List[int], k: int) -> List[int]:
        arr.sort()
        n = len(arr)
        m = arr[(n - 1) // 2]
        
        left, right = 0, n - 1
        res = []
        
        while len(res) < k:
            if abs(arr[right] - m) >= abs(arr[left] - m):
                res.append(arr[right])
                right -= 1
            else:
                res.append(arr[left])
                left += 1
                
        return res
