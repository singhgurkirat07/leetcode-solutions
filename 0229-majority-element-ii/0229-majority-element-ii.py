class Solution:
    def majorityElement(self, nums: list[int]) -> list[int]:
        candid1 = candid2 = None
        freq1 = freq2 = 0

        for num in nums:
            if num == candid1:
                freq1 += 1
            elif num == candid2:
                freq2 += 1
            elif freq1 == 0:
                candid1 = num
                freq1 = 1
            elif freq2 == 0:
                candid2 = num
                freq2 = 1
            else:
                freq1 -= 1
                freq2 -= 1

        ans = []

        for candid in (candid1, candid2):
            if candid is not None and nums.count(candid) > len(nums) // 3:
                ans.append(candid)

        return ans