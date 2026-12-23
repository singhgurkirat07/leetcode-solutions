class Solution:
    def twoSum(self, nums: list[int], target: int) -> list[int]:
        memo={}
        for i in range(len(nums)):
            memo[nums[i]]=i 
        for i in range(len(nums)):
            if target-nums[i] in memo and memo[target-nums[i]]!=i:
                return memo[target-nums[i]],i

                   