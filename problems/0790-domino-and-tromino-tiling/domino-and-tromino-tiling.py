# dp - sposób z dwoma funkcjami
class Solution:
    def numTilings(self, n: int) -> int:
        MOD = 10**9 + 7
        # f[m] - liczba układów planszy 2 x m
        # g[m] - liczba układów planszy z pełnymi m-1 kolumnami i jedną komórką w kolumnie m
        f = [0] * (n + 2)  # '+2' to tylko zabezpieczenie, gdyby 'n' było małe
        g = [0] * (n + 2)
        f[0] = f[1] = 1
        g[1] = 0

        for m in range(2, n + 1):
            g[m] = (g[m - 1] + f[m - 2]) % MOD
            f[m] = (f[m - 1] + f[m - 2] + 2 * g[m - 1]) % MOD

        return f[n]


# Również dp, ale zoptymalizowaliśmy rozwiązanie do 1 funkcji (logika ta sama)
class Solution:
    def numTilings(self, n: int) -> int:
        MOD = 10**9 + 7
        if n <= 2:
            return n

        # dp[i] - liczba układów planszy 2 x i
        dp = [0] * (n + 1)
        dp[0], dp[1], dp[2] = 1, 1, 2

        for i in range(3, n + 1):
            dp[i] = (2 * dp[i - 1] + dp[i - 3]) % MOD

        return dp[n]