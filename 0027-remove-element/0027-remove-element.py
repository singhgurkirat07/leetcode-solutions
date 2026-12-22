class Solution:
    def removeElement(self, nums: list[int], val: int) -> int:
        begin=0
        end=len(nums)-1

        while end>=begin:
            if nums[begin]==val:
                nums[begin],nums[end]=nums[end],nums[begin]
                end-=1
            else:
                begin+=1
        return begin