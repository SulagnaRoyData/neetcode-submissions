class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        s=set(nums)

        b=0 
        
        for i in s:
            if (i-1) not in s:
                j = i + 1
                while j in s:
                    j += 1
                b = max(b, j - i)
        
        return b