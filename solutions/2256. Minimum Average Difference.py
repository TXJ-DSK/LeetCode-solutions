# O(N) time, O(1) space
class Solution:
    def minimumAverageDifference(self, nums: list[int]) -> int:
        numsSum = sum(nums)
        n = len(nums)
        result = 0
        minAvgDiff = numsSum
        prefixSum = 0
        for i in range(len(nums)):
            prefixSum += nums[i]
            firstAvg = math.floor(prefixSum / (i+1))
            lastAvg = math.floor((numsSum - prefixSum) / max(1, (len(nums) - i - 1)))
            #print(f"i={i},prefixSum={prefixSum},firstAvg={firstAvg},lastAvg={lastAvg}")
            if abs(firstAvg - lastAvg) < minAvgDiff:
                result = i
                minAvgDiff = abs(firstAvg - lastAvg)
        return result
