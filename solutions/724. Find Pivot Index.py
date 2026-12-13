# O(N) time, O(1) space
class Solution:
    def pivotIndex(self, nums: list[int]) -> int:
        idx = 0
        leftSum = 0
        rightSum = sum(nums)
        while idx < len(nums):
            rightSum -= nums[idx]
            if leftSum == rightSum:
                return idx
            leftSum += nums[idx]
            idx += 1
        return -1
