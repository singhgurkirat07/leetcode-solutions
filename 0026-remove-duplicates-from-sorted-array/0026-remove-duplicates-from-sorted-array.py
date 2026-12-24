class Solution:
    def removeDuplicates(self, nums: list[int]) -> int:
        ptr=0
        i=1

        while i<len(nums):
            if nums[ptr]==nums[i]:
                nums.pop(i)
            else:
                ptr=i
                i+=1
        return len(nums)