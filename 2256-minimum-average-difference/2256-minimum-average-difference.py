class Solution:
    def minimumAverageDifference(self, nums: list[int]) -> int:
        n = len(nums)
        totalsum = sum(nums)
        minavgdiff = float('inf')
        idx = 0
        smtillnow = 0
        for i in range(n):
            smtillnow += nums[i]  
            leftdiff = (smtillnow//(i+1)) if (i+1) != 0 else 0
            rightdiff = ((totalsum-smtillnow)//(n-i-1)) if (n-i-1)!=0 else 0
            diff = abs(leftdiff-rightdiff)

            if diff < minavgdiff:
                if diff == 0:
                    return i
                minavgdiff = diff
                idx = i

                
        return idx
             



              

