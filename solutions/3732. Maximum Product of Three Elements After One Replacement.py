# O(N) time, O(1) space
class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        maxNum, secondMaxNum = 0, 0
        for n in nums:
            secondMaxNum = max(secondMaxNum, abs(n))
            maxNum, secondMaxNum = max(maxNum, secondMaxNum), min(maxNum, secondMaxNum)
        return 100000 * maxNum * secondMaxNum
