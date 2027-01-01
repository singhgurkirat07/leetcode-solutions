# The isBadVersion API is already defined for you.
# def isBadVersion(version: int) -> bool:

class Solution:
    def firstBadVersion(self, n: int) -> int:
        def binary(left,right):
            left=left
            right=right

            if left>=right:
                return left

            mid=left+(right-left)//2
            if isBadVersion(mid)==True:
                return binary(left,mid)
            else:
                return binary(mid+1,right)
                
        return binary(1,n)