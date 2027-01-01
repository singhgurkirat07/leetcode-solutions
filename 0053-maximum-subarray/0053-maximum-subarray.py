class Solution:
    def maxSubArray(self, nums: list[int]) -> int:
        total=0
        maxi=float('-inf')

        for num in nums:
            total+=num
            maxi=max(maxi,total)
            if total<0:
                total=0
        return maxi