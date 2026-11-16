# DP 
class Solution:
    def canWinNim(self, n: int) -> bool:
        # Czy wygram mając 'i' kamieni?
        dp = [False] * (n + 1)

        if n <= 2:
            return True
        dp[1] = dp[2] = True

        for i in range(3, n+1):
            if dp[i-1] and dp[i-2] and dp[i-3]:
                dp[i] = False
            else:
                dp[i] = True

        return dp[n]
            

# matematycznie
class Solution:
    def canWinNim(self, n: int) -> bool:
        return n % 4 != 0