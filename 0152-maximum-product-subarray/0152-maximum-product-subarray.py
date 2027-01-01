class Solution:
    def maxProduct(self, nums: list[int]) -> int:
        maxim=nums[0]
        minim=nums[0]
        ans=nums[0]

        for num in nums[1:]:
            if num<0:
                maxim,minim=minim,maxim

            maxim=max(num,num*maxim)
            minim=min(num,num*minim)
            ans=max(ans,maxim)
        return ans
