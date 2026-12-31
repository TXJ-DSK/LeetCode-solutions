# O(1) time, O(1) space
class Solution:
    def findCenter(self, edges: list[list[int]]) -> int:
        for node in edges[1]:
            if node in edges[0]:
                return node
        return -1
