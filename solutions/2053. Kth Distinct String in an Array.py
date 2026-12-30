# O(N) time, O(N) space
class Solution:
    def kthDistinct(self, arr: list[str], k: int) -> str:
        strings = set()
        distinctStrings = set()
        for s in arr:
            if s not in strings:
                strings.add(s)
                distinctStrings.add(s)
            else:
                distinctStrings.discard(s)
        count = 0
        for s in arr:
            if s in distinctStrings:
                count += 1
                if count == k:
                    return s
        return ""
