# Moja wersja
class Solution:
    def rotate(self, matrix: list[list[int]]) -> None:
        """
        Do not return anything, modify matrix in-place instead.
        """
        # Najpierw odbijamy na ukos, potem w poziomie
        # [1, 2, 3]    [1, 4, 7]    [7, 4, 1]
        # [4, 5, 6]    [2, 5, 8]    [8, 5, 2]
        # [7, 8, 9]    [3, 6, 9]    [9, 6, 3]

        counter = 0
        n = len(matrix) * len(matrix)
        for y in range(0, len(matrix)):
            for x in range(y, len(matrix)):
                matrix[y][x], matrix[x][y] = matrix[x][y], matrix[y][x]

        for y in range(0, len(matrix)):
            for x in range(0, len(matrix) // 2):
                matrix[y][x], matrix[y][len(matrix) - 1 - x] = matrix[y][len(matrix) - 1 - x], matrix[y][x]


# Wersja 4 komórki na raz
class Solution:
    def rotate(self, matrix: list[list[int]]) -> None:
        # Obrót warstwami: cztery komórki naraz
        # Złożoność: czas O(n^2), pamięć O(1)

        size = len(matrix)
        for y in range(size // 2):                 # kolejne warstwy
            for x in range(y, size - 1 - y):       # bez ostatniej komórki warstwy
                top = matrix[y][x]
                matrix[y][x] = matrix[size - 1 - x][y]
                matrix[size - 1 - x][y] = matrix[size - 1 - y][size - 1 - x]
                matrix[size - 1 - y][size - 1 - x] = matrix[x][size - 1 - y]
                matrix[x][size - 1 - y] = top