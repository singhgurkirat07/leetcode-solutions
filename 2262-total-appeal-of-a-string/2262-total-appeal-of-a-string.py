class Solution:
    def appealSum(self, s: str) -> int:
        dp=[0]*len(s)
        memo={}

        for i in range(len(s)):
            prev=memo.get(s[i],-1)
            contri=i-prev

            if i==0:
                dp[i]=1
            else:
                dp[i]=dp[i-1]+contri
            
            memo[s[i]]=i
        
        return sum(dp)
