# O(N) time, O(N) space
class Solution:
    def toggleLightBulbs(self, bulbs: list[int]) -> list[int]:
        lightBulbsOn = [False] * 101
        for idx in bulbs:
            lightBulbsOn[idx] = not lightBulbsOn[idx]
        result = []
        for i in range(1, 101):
            if lightBulbsOn[i]:
                result.append(i)
        return result
        
