# O(1) time, O(1) space
class Solution:
    def bulbSwitch(self, n: int) -> int:
        return math.floor(math.sqrt(n))
