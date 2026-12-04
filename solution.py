class Solution:
    def firstMatchingIndex(self, s: str) -> int:

        if len(s) == 1:
            return 0
        for i in range(0, len(s)):
            a = s[i]    
            b = s[len(s) - i - 1]
            if i + 1 == len(s):
                i = -1
                break 
            if a == b:
                break

        return i

