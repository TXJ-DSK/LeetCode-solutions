# O(N) time, O(1) space
from collections import Counter
class Solution:
    def minDeletion(self, s: str, k: int) -> int:
        frenquencies = sorted(list(Counter(s).values()), reverse=True)
        return sum(frenquencies[k:])
