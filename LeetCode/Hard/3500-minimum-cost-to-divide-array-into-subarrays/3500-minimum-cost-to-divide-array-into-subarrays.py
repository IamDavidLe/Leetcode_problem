class Solution:
    def minimumCost(
        self,
        nums: list[int],
        cost: list[int],
        k: int
    ) -> int:

        n = len(nums)

        prefix_nums = [0] * (n + 1)
        prefix_cost = [0] * (n + 1)

        for i in range(n):
            prefix_nums[i+1] = prefix_nums[i] + nums[i]
            prefix_cost[i+1] = prefix_cost[i] + cost[i]

        dp = [float("inf")] * (n + 1)
        dp[0] = 0

        for i in range(1, n + 1):
            for j in range(i):

                segment_cost = (
                    prefix_nums[i]
                    * (prefix_cost[i] - prefix_cost[j])
                )

                extra_cost = k * (
                    prefix_cost[n] - prefix_cost[j]
                )

                dp[i] = min(
                    dp[i],
                    dp[j] + segment_cost + extra_cost
                )

        return dp[n]