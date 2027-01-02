class Solution:
    def getRow(self, rowIndex: int) -> list[int]:
        arr=[1]
        ans=1
        for i in range(rowIndex):
            ans*=(rowIndex-i)
            ans//=(i+1)
            arr.append(ans)
        return arr