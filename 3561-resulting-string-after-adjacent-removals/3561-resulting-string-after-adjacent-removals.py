class Solution:
    def resultingString(self, s: str) -> str:
        
        stk = []

        for i in s:
            if stk and abs(ord(stk[-1])-ord(i)) in (1,25):
                stk.pop()
            else:
                stk.append(i)
        return "".join(stk)             