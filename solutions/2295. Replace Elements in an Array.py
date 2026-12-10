# O(N + M) time, O(N) space
class Solution:
    def arrayChange(self, nums: list[int], operations: list[list[int]]) -> list[int]:
        num_idx = dict()
        for i in range(len(nums)):
            num_idx[nums[i]] = i
        for before, after in operations:
            idx = num_idx[before]
            del num_idx[before]
            nums[idx] = after
            num_idx[after] = idx
        return nums
