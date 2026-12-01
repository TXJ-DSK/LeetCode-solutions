# O(logN) time, O(1) space
class Solution:
    def hasAlternatingBits(self, n: int) -> bool:
        prevBit = n % 2
        n = n // 2
        while n > 0:
            bit = n % 2
            if bit == prevBit:
                return False
            prevBit = bit
            n = n // 2
        return True
