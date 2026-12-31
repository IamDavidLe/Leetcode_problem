class Solution:
    def maximumSaleItems(self, items: List[List[int]], budget: int) -> int:
        n = len(items)

        # Count each factor's frequency
        freq = [0] * (n + 1)
        min_price = float("inf")

        for factor, price in items:
            freq[factor] += 1
            min_price = min(min_price, price)

        # divisible_count[f] = number of items whose factor is divisible by f
        divisible_count = [0] * (n + 1)

        for f in range(1, n + 1):
            for multiple in range(f, n + 1, f):
                divisible_count[f] += freq[multiple]

        # (price, number of copies that can give one free item)
        bonus_batches = []

        for factor, price in items:
            gain = divisible_count[factor] - 1

            # Buying one bonus copy gives 2 total items.
            # Only consider it if it is not worse than buying
            # two copies of the cheapest item.
            if gain > 0 and price <= 2 * min_price:
                bonus_batches.append((price, gain))

        # Cheapest 2-item purchases first
        bonus_batches.sort()

        answer = 0

        for price, gain in bonus_batches:
            copies = min(gain, budget // price)

            budget -= copies * price
            answer += copies * 2

        # All remaining purchases give only 1 item,
        # so use the cheapest item.
        answer += budget // min_price

        return answer
