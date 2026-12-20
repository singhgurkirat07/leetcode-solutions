class Solution:
    def subArrayRanges(self, nums: list[int]) -> int:
        sum=0
        for i in range(len(nums)):
            maxim = nums[i]
            minim =  nums[i]
            for j in range(i,len(nums)):
                maxim=max(maxim,nums[j])
                minim=min(minim,nums[j])
                sum+=maxim-minim

        return sum