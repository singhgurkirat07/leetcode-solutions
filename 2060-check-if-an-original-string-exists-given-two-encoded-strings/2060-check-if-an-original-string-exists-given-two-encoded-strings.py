
class Solution:
    def possiblyEquals(self, s1: str, s2: str) -> bool:

        n, m = len(s1), len(s2)

        dp = [[set() for _ in range(m + 1)] for _ in range(n + 1)]

        dp[0][0].add(0)

        for i in range(n + 1):
            for j in range(m + 1):

                for diff in dp[i][j]:

                    # Read numbers from s1
                    if i < n and s1[i].isdigit():
                        num = 0
                        for k in range(i, min(i + 3, n)):
                            if not s1[k].isdigit():
                                break
                            num = num * 10 + int(s1[k])
                            dp[k + 1][j].add(diff + num)

                    # Read numbers from s2
                    if j < m and s2[j].isdigit():
                        num = 0
                        for k in range(j, min(j + 3, m)):
                            if not s2[k].isdigit():
                                break
                            num = num * 10 + int(s2[k])
                            dp[i][k + 1].add(diff - num)

                    # s1 has unmatched characters
                    if diff > 0 and j < m and s2[j].isalpha():
                        dp[i][j + 1].add(diff - 1)

                    # s2 has unmatched characters
                    elif diff < 0 and i < n and s1[i].isalpha():
                        dp[i + 1][j].add(diff + 1)

                    # Both characters must match
                    elif diff == 0 and i < n and j < m:
                        if s1[i].isalpha() and s2[j].isalpha():
                            if s1[i] == s2[j]:
                                dp[i + 1][j + 1].add(0)

        return 0 in dp[n][m]
