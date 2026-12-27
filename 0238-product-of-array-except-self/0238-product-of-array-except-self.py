class Solution:
    def productExceptSelf(self, nums: list[int]) -> list[int]:
        arr=[1]*len(nums)
        suf=1
        pre=1

        for i in range(len(nums)-1,-1,-1):
            arr[i]*=suf
            suf*=nums[i]
        
        for i in range(len(nums)):
            arr[i]*=pre
            pre*=nums[i]

        return arr