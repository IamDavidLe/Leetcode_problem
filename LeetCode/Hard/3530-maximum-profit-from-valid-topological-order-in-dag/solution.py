class Solution:
    def maxProfit(self, n: int, edges: List[List[int]], score: List[int]) -> int:
        pre = [0] * n
        for u, v in edges:
            pre[v] |= (1 << u)
            
        total_states = 1 << n
        dp = [-1] * total_states
        dp[0] = 0
        
        for mask in range(total_states):
            if dp[mask] == -1:
                continue
                
            pos = mask.bit_count() + 1
            current_profit = dp[mask]
            
            for i in range(n):
                if not (mask & (1 << i)) and (mask & pre[i]) == pre[i]:
                    next_mask = mask | (1 << i)
                    new_profit = current_profit + score[i] * pos
                    if new_profit > dp[next_mask]:
                        dp[next_mask] = new_profit
                        
        return dp[total_states - 1]
