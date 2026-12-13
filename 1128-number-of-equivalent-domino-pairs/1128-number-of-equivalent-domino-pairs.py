import math
class Solution:

  def numEquivDominoPairs(self, dominoes: list[list[int]]) -> int:
    count = {}
    for domino in dominoes:
      key = frozenset(domino)
      count[key] = 1 + count.get(key, 0)

    pairs = 0
    for val in count.values():
      pairs += math.comb(val, 2)

    return pairs
