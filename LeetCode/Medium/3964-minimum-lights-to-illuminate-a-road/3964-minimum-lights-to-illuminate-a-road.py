class Solution:
    def minLights(self, lights: list[int]) -> int:
        n = len(lights)
        diff = [0] * (n + 1)
        
        # Step 1: Mark intervals covered by existing bulbs using a difference array
        for i, v in enumerate(lights):
            if v > 0:
                left = max(0, i - v)
                right = min(n - 1, i + v)
                diff[left] += 1
                diff[right + 1] -= 1
                
        # Step 2: Greedily place new bulbs (each covers up to 3 positions)
        ans = 0
        curr_coverage = 0
        i = 0
        
        # Precompute coverage per index
        is_lit = [False] * n
        for idx in range(n):
            curr_coverage += diff[idx]
            if curr_coverage > 0:
                is_lit[idx] = True
                
        while i < n:
            if is_lit[i]:
                i += 1
            else:
                # Place a bulb at min(n - 1, i + 1) to cover [i, i + 1, i + 2]
                ans += 1
                i += 3
                
        return ans
