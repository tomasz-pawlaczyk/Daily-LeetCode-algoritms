# Podejście matematyczne
# czas O(m + n) (liczenie silni), pamięć O(1).
# class Solution:
#     def uniquePaths(self, m: int, n: int) -> int:
#         def silnia(x):
#             i = 1
#             result = 1
#             while i <= x:
#                 result *= i
#                 i += 1
#             return result

#         return silnia(n+m-2) // silnia(n-1) // silnia(m-1)

# Robot musi zrobić dokładnie m - 1 ruchów w dół i n - 1 ruchów w prawo, niezależnie od drogi. Razem to m + n - 2 ruchów. Ścieżka jest jednoznacznie określona przez to, które z tych m + n - 2 pozycji w ciągu ruchów są ruchami w dół (reszta to ruchy w prawo). Wybierasz więc m - 1 miejsc spośród m + n - 2, czyli liczba dwumianowa powyżej.


# DP 2D 
# złożoność: czas O(m * n), pamięć O(m * n) 
class Solution:
    def uniquePaths(self, m: int, n: int) -> int:
        # dp[y][x] - oznacza ilość sposobów, aby stanąć w polu (x, y) 
        dp = [[0] * (n+1) for _ in range(m+1)]
        dp[0][1] = 1

        for y in range(1, m + 1):
            for x in range(1, n + 1):
                dp[y][x] = dp[y][x-1] + dp[y-1][x]
        
        return dp[-1][-1]

        
# DP 1D 
# złożoność: czas O(m * n), pamięć O(n) 
class Solution:
    def uniquePaths(self, m: int, n: int) -> int:
        # dp[x] - liczba ścieżek do pola w kolumnie 'x' w przetworzanym wierszu
        dp = [0] * (n+1)
        dp[1] = 1

        for y in range(1, m+1):
            for x in range(1, n+1):
                dp[x] = dp[x-1] + dp[x]

        return dp[-1]

# [0, 1, 2, 3, 4, 5, 6, 7]
# [0, 1, 0, 0, 0, 0, 0, 0]

# [0, 1, 1, 1, 1, 1, 1, 1]
# [0, 1, 2, 3, 4, 5, 6, 7]
# [0, 1, 3, 6,10,15,21,28]