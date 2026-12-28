class Solution:
    def minLights(self, lights: list[int]) -> int:
        diff=[0]*(len(lights)+1)

        for i in range(len(lights)):
            if lights[i]>0:
                left=max(0,i-lights[i])
                right=min(len(lights)-1,i+lights[i])

                diff[left]+=1
                diff[right+1]-=1
        ans = 0
        coverage = 0

        for i in range(len(lights)):
            coverage += diff[i]

            if coverage == 0:
                ans += 1

        # Place bulb at min(i+1, n-1)
                right = min(len(lights)-1, i+2)

        # Newly installed bulb covers current position
                coverage += 1

        # Its illumination ends after right
                diff[right+1] -= 1

        return ans