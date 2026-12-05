# O(N) time, O(N) space
class Solution:
    def resultingString(self, s: str) -> str:
        stack = []
        for i in range(len(s)):
            if len(stack) == 0:
                stack.append(s[i])
            elif (ord(s[i]) + 1) % 26 == ord(stack[-1]) % 26 or (ord(s[i]) - 1) % 26 == ord(stack[-1]) % 26:
                stack.pop()
            else:
                stack.append(s[i])
        return "".join(stack)
