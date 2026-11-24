# Wzorcowe z pamięcią O(n)
class Solution:
    def minimumTotal(self, triangle: list[list[int]]) -> int:
        # dp[x] = minimalna suma ścieżki od pozycji x w aktualnie przetwarzanym wierszu
        #         w dół do ostatniego wiersza trójkąta
        dp = triangle[-1][:]  # kopia ostatniego wiersza: dla niego ścieżka to sam element

        for y in range(len(triangle) - 2, -1, -1):
            for x in range(y + 1):  # wiersz y ma y + 1 elementów
                dp[x] = triangle[y][x] + min(dp[x], dp[x + 1])
  
        return dp[0]



# Moje z pamięcią O(n)
# class Solution:
#     def minimumTotal(self, triangle: list[list[int]]) -> int:
#         height = len(triangle)
#         dp = [0] * height

#         for y in range(0, height):
#             for x in range(y, -1, -1):
#                 if x == 0:
#                     dp[x] += triangle[y][x] 

#                 elif x == y:
#                     dp[x] = triangle[y][x] + dp[x-1]
                    
#                 else:
#                     dp[x] = triangle[y][x] + min(dp[x], dp[x-1])
                    
#         return min(dp)




# class Solution:
#     def minimumTotal(self, triangle: list[list[int]]) -> int:
#         height = len(triangle)
#         # dp[y][x] - minimalny koszt dojścia od góry do komórki (x, y)
#         dp = [[float('inf')] * (height + 1) for _ in range(height + 1)]
#         dp[0][1] = 0

#         for y in range(1, height + 1):
#             for x in range(1, y + 1):
#                 minimum = min(dp[y-1][x], dp[y-1][x-1])
#                 dp[y][x] = triangle[y-1][x-1] + minimum

#         return min(dp[-1])



    # [0]
    # [0, 2]
    # [0, 3, 4]
    # [0, 6, 5, 7]
    # [0, 4, 1, 8, 3]    