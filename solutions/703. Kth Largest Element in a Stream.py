# O(K) space, init O(NlogK) time, add O(logK) time
import heapq
class KthLargest:

    def __init__(self, k: int, nums: list[int]):
        self.minHeap = nums[:k]
        self.k = k
        heapq.heapify(self.minHeap)
        for i in range(k, len(nums)):
            heapq.heappushpop(self.minHeap, nums[i])

    def add(self, val: int) -> int:
        if len(self.minHeap) < self.k:
            heapq.heappush(self.minHeap, val)
        else:
            heapq.heappushpop(self.minHeap, val)
        return self.minHeap[0]
        


# Your KthLargest object will be instantiated and called as such:
# obj = KthLargest(k, nums)
# param_1 = obj.add(val)
