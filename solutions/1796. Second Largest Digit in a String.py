# O(N) time, O(1) space
class Solution:
    def secondHighest(self, s: str) -> int:
        first, second = -1, -1
        cnt = Counter(s)
        for c in cnt.keys():
            if c.isdigit():
                d = int(c)
                second = max(second, d)
                first, second = max(first, second), min(first, second)
        return second
