class Solution:
    def minimumCost(self, cost1: int, cost2: int, costBoth: int, need1: int, need2: int) -> int:
        common = min(need1, need2)

        # Cost for requirements shared by both types
        shared_cost = common * min(costBoth, cost1 + cost2)

        # Cost for remaining requirements
        remaining1 = (need1 - common) * min(cost1, costBoth)
        remaining2 = (need2 - common) * min(cost2, costBoth)

        return shared_cost + remaining1 + remaining2
