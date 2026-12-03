# O(N) time, O(N) space
from collections import Counter
class Solution:
    def findShortestSubArray(self, nums: list[int]) -> int:
        cnt = Counter(nums)
        max_occ_ele = []
        max_occ = 0
        for ele in cnt:
            if cnt[ele] > max_occ:
                max_occ_ele = [ele]
                max_occ = cnt[ele]
            elif cnt[ele] == max_occ:
                max_occ_ele.append(ele)
        start_and_end = dict()
        for ele in max_occ_ele:
            start_and_end[ele] = [-1, -1]
        for i in range(len(nums)):
            ele = nums[i]
            if ele in start_and_end:
                if start_and_end[ele][0] == -1:
                    start_and_end[ele][0] = i
                    start_and_end[ele][1] = i
                else:
                    start_and_end[ele][1] = i
        result = len(nums)
        for ele in start_and_end:
            result = min(result, start_and_end[ele][1] - start_and_end[ele][0] + 1)
        #print(start_and_end)
        return result
