class Solution:
    def longestCommonSubsequence(self, text1: str, text2: str) -> int:
        # Oznacza maksymalną ilość wspólnych znaków do 'x' znaku tekst2 i 'y' tekst1
        dp = [[0] * (len(text2) + 1) for _ in range(len(text1) + 1)]
        
        for y in range(1, len(text1) + 1):
            for x in range(1, len(text2) + 1):
                dp[y][x] = max(dp[y-1][x], dp[y][x-1])
                if text1[y-1] == text2[x-1]:
                    dp[y][x] = dp[y-1][x-1] + 1

        return dp[-1][-1]


    # [0, b, a, c, d, e]
    # [a, 0, 1, 1, 1, 1]
    # [c, 0, 1, 2, 2, 2]
    # [d, 0, 1, 2, 3, 3]
    # [b, 0, 1, 2, 3, 3]
    # [e, 0, 1, 2, 3, 4]


# class Solution:
#     def longestCommonSubsequence(self, text1: str, text2: str) -> int:
#         # krótszy tekst robimy text2, żeby wiersze miały długość min(n, m) + 1
#         if len(text2) > len(text1):
#             text1, text2 = text2, text1

#         # prev = wiersz y-1, curr = wiersz y tablicy dp z wersji 2D
#         prev = [0] * (len(text2) + 1)

#         for y in range(1, len(text1) + 1):
#             curr = [0] * (len(text2) + 1)  # curr[0] = 0, jak kolumna bazowa
#             for x in range(1, len(text2) + 1):
#                 if text1[y - 1] == text2[x - 1]:
#                     curr[x] = prev[x - 1] + 1          # przekątna
#                 else:
#                     curr[x] = max(prev[x], curr[x - 1])  # górna, lewa
#             prev = curr  # wiersz y staje się wierszem y-1 w kolejnym obrocie

#         return prev[-1]