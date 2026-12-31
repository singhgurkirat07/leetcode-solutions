class Solution:
    def missingNumber(self, nums: list[int]) -> int:
        ans=len(nums)
        for i,num in enumerate(nums):
            ans^=i^num
        return ans
        #here as we need to xor 0->n first then xor elements of nums ,we do it both in one step

        #this is the xor appraoch