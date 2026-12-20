# O(N) time, O(1) space
class Solution:
    def isPrefixString(self, s: str, words: list[str]) -> bool:
        i = 0
        n = len(s)
        for word in words:
            if i >= n:
                return True
            for c in word:
                if i >= n:
                    return False
                if s[i] != c:
                    return False
                i += 1
        if i >= n:
            return True
        else:
            return False
