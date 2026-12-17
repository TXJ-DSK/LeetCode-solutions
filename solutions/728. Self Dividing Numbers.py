# O(NlogN) time, O(N) space
class Solution:
    def selfDividingNumbers(self, left: int, right: int) -> list[int]:
        result = []
        for num in range(left, right+1):
            s = str(num)
            isSelfDividing = True
            for c in s:
                d = int(c)
                if d == 0 or num % d != 0:
                    isSelfDividing = False
                    break
            if isSelfDividing:
                result.append(num)
        return result
