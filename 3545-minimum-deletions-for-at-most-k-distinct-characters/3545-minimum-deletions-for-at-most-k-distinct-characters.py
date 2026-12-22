class Solution:
    def minDeletion(self, s: str, k: int) -> int:
        cnt=0
        cpy={}

        for ch in s:
            if ch in cpy:
                cpy[ch]+=1
            else:
                cpy[ch]=1
        
        freq=sorted(cpy.values(),reverse=True)
        
        for i in range(k,len(freq)):
            cnt+=freq[i]

        return cnt