class Solution:
    def removeDuplicates(self, nums: list[int]) -> int:
        ptr=0
        i=1
        cnt=0

        while i<len(nums):
            if nums[ptr]==nums[i]:
                cnt+=1
                if cnt>=2:
                    nums.pop(i)
                else:
                    i+=1
            else:
                ptr=i
                i+=1
                cnt=0
        return len(nums)
            