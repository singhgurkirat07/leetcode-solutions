class Solution:
    def generate(self, numRows: int) -> list[list[int]]:
        arr=[]
        for i in range(numRows):
            a=1
            ans=[1]
            for j in range(i-1):
                a*=(i-j)
                a//=j+1
                ans.append(a)
            if i>0:
                ans.append(1)
            arr.append(ans)
        return arr