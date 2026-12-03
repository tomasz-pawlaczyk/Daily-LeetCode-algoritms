# Złożoność: czas O( (8 + 1)*nm), pamięć O(1)
class Solution:
    def gameOfLife(self, board: list[list[int]]) -> None:
        """
        Do not return anything, modify board in-place instead.
        """

        # konstrukcja: 
        # A = liczba_sąsiadów
        # liczba = 10 * A + wartość_własna
        # liczba = 10 * A ∈ [0, 8] + B ∈ [0, 1]

        def count_neighbours(x, y):
            sasiedzi = 0
            for xi in range(-1, 2, 1):
                for yi in range(-1, 2, 1):
                    if (y+yi) >= 0 and (y+yi) < len(board) and (x+xi) >= 0 and (x+xi) < len(board[0]) and (xi, yi) != (0, 0):
                        sasiedzi += board[y+yi][x+xi] % 10
            return sasiedzi

        # Pierwsze przejście: transformacja na złożoną
        for y in range(0, len(board)):
            for x in range(0, len(board[0])):
                board[y][x] = count_neighbours(x, y)*10 + board[y][x]
        # print(*board, sep="\n")

        # Drugie przejście: powrót do prostej formy
        for y in range(0, len(board)):
            for x in range(0, len(board[0])):
                neighbours = board[y][x] // 10
                value = board[y][x] % 10
                if value == 1:
                    if neighbours == 2 or neighbours == 3:
                        board[y][x] = 1
                    else:
                        board[y][x] = 0
                else:
                    if neighbours == 3:
                        board[y][x] = 1
                    else:
                        board[y][x] = 0

        # print(*board, sep="\n")


# WZORCOWE
# 0 (00): była martwa, będzie martwa
# 1 (01): była żywa, będzie martwa
# 2 (10): była martwa, będzie żywa
# 3 (11): była żywa, będzie żywa
class Solution:
    def gameOfLife(self, board: list[list[int]]) -> None:
        m, n = len(board), len(board[0])

        def count_neighbours(y, x):
            total = 0
            for dy in (-1, 0, 1):
                for dx in (-1, 0, 1):
                    if (dy, dx) == (0, 0):
                        continue
                    ny, nx = y + dy, x + dx
                    if 0 <= ny < m and 0 <= nx < n:
                        total += board[ny][nx] & 1   # bit 0 = stary stan
            return total

        # przejście 1: bit 1 = następny stan
        for y in range(m):
            for x in range(n):
                k = count_neighbours(y, x)
                alive = board[y][x] & 1
                if k == 3 or (alive and k == 2):
                    board[y][x] |= 2

        # przejście 2: następny stan przesuwamy do bitu 0
        for y in range(m):
            for x in range(n):
                board[y][x] >>= 1  
        


from collections import Counter

# Problem: tablica jest skończona, a plansza nieskończona. Żywe komórki
# przy brzegu rodzą komórki poza tablicą, a gęsta tablica marnuje pamięć
# na martwą przestrzeń.
#
# Rozwiązanie: trzymamy tylko żywe komórki w zbiorze współrzędnych.
# Brak brzegu (współrzędne mogą być dowolne), koszt kroku to O(L),
# gdzie L to liczba żywych komórek.
#
# Kompromis: dla bardzo gęstych plansz tablica jest szybsza, a wersja
# ze zbiorem nie jest in-place (tworzy nowy zbiór).


def step(live: set[tuple[int, int]]) -> set[tuple[int, int]]:
    # licznik żywych sąsiadów dla każdej komórki obok żywej
    counts = Counter(
        (y + dy, x + dx)
        for y, x in live
        for dy in (-1, 0, 1)
        for dx in (-1, 0, 1)
        if (dy, dx) != (0, 0)
    )
    # 3 sąsiadów -> żywa; 2 sąsiadów -> żywa tylko, jeśli już żyła
    return {cell for cell, k in counts.items()
            if k == 3 or (k == 2 and cell in live)}