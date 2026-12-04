class Solution:
    def firstMatchingIndex(self, s: str) -> int:
        n = len(s)
        l = n//2 if len(s)%2 == 0 else n//2+1
        for i in range(l):
            if s[i] == s[n-i-1]:
                return i
        return -1        