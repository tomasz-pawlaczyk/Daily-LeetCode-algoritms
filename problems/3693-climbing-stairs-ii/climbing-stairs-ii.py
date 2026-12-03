class Solution:
    def climbStairs(self, n: int, costs: List[int]) -> int:
        # dp[i] - minimalny koszt dotarcia na pole 'i'
        dp = [float('inf')] * (n + 1)

        if n == 1:
            return 1 + costs[0]

        dp[0] = 0
        dp[1] = 1 + costs[0]
        dp[2] = min(4 + dp[0], 1 + dp[1]) + costs[1]

        for i in range(3, n + 1):
            a = dp[i-3] + 9
            b = dp[i-2] + 4
            c = dp[i-1] + 1
            dp[i] = min(a, b, c) + costs[i-1]
        
        return dp[-1]


# Stała pamięć
class Solution:
    def climbStairs(self, n: int, costs: List[int]) -> int:
        if n == 1:
            return 1 + costs[0]

        # dp[i-3], dp[i-2], dp[i-1] dla i = 3
        dp0 = 0
        dp1 = 1 + costs[0]
        dp2 = min(4 + dp0, 1 + dp1) + costs[1]

        for i in range(3, n + 1):
            a = dp0 + 9
            b = dp1 + 4
            c = dp2 + 1
            new = min(a, b, c) + costs[i-1]

            # przesuń okno o jedno pole w prawo
            dp0, dp1, dp2 = dp1, dp2, new

        return dp2


