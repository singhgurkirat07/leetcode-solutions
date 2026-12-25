class Solution:
    def maxProfit(self, prices: list[int]) -> int:
        maxprof=0
        min_val = float('inf')

        for i in range(len(prices)):
            if min_val > prices[i]:
                min_val=prices[i]
            
            maxprof=max(maxprof,prices[i]-min_val)
        return maxprof