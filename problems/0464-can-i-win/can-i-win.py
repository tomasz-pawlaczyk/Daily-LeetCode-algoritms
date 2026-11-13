# Złożoność: czas O(n * 2^n), pamięć O(2^n), gdzie n = maxChoosableInteger
# Złożoność stanów (masek) jest najwyżej 2^n, każdy liczony raz w pętli O(n),
# więc czas O(n * 2^n); pamięć O(2^n) na memo (stos rekurencji to tylko O(n)).
class Solution:
    def canIWin(self, maxChoosableInteger: int, desiredTotal: int) -> bool:
        if desiredTotal <= 0:
            return True
        # suma wszystkich liczb jest za mała, nikt nie dobije do celu
        if maxChoosableInteger * (maxChoosableInteger + 1) // 2 < desiredTotal:
            return False

        memo = {}  # maska użytych liczb -> czy wygrywa gracz na ruchu

        def wins(mask, remaining):
            if mask in memo:
                return memo[mask]
            for num in range(1, maxChoosableInteger + 1):
                bit = 1 << (num - 1)
                if mask & bit:  # liczba już użyta
                    continue
                if num >= remaining:  # ten ruch od razu kończy grę wygraną
                    memo[mask] = True
                    return True
                # po tym ruchu przeciwnik przegrywa
                if not wins(mask | bit, remaining - num):
                    memo[mask] = True
                    return True
            memo[mask] = False  # żaden ruch nie daje wygranej
            return False

        return wins(0, desiredTotal)


# 1. Maska bitowa
# Bit (num - 1) jest ustawiony, gdy liczba num została wzięta:
#     liczba:      3   2   1
#     numer bitu:  2   1   0
#     mask = 0b101  ->  wzięte są 1 i 3
# Maska 0 = nic nie wzięto, 2^n - 1 = wzięto wszystko.
#   1 << k      tylko bit k ustawiony: 1<<0=001, 1<<1=010, 1<<2=100
#   mask & bit  niezerowe <=> liczba już wzięta
#               0b101 & 0b010 = 0b000 (wolna)
#               0b101 & 0b100 = 0b100 (zajęta)
#   mask | bit  ustawia bit: 0b101 | 0b010 = 0b111
#               tworzy NOWĄ liczbę, więc nic nie trzeba cofać po rekurencji
#
# 2. Słownik zamiast tablicy 2D
# Stan gry to podzbiór wziętych liczb (do 2^n stanów), a nie (tura, liczba).
# memo: maska -> czy gracz na ruchu wygra. Sama maska wystarcza jako klucz,
# bo remaining (suma wziętych) i kolej (parzystość bitów) z niej wynikają.
# Słownik trzyma tylko odwiedzone stany, a gra często kończy się wcześniej.
#
# 3. DFS
# Rekurencja z memo wprost wyraża regułę: gracz wygrywa, jeśli ma ruch, który
# kończy grę albo zostawia przeciwnika w przegranej. Odwiedza tylko osiągalne
# stany (iteracja po wszystkich maskach przeglądałaby też nieosiągalne),
# a głębokość to najwyżej n.
#
# Wizualizacja: maxChoosableInteger = 3, desiredTotal = 4 -> False
# (A = pierwszy gracz, B = drugi, maska zapisana binarnie)
#
# wins(000, rem=4)                     A na ruchu
# |
# |-- A bierze 1 (1 < 4): czy B przegra w wins(001, rem=3)?
# |     wins(001, 3)                   B na ruchu
# |     |-- B bierze 2 (2 < 3): czy A przegra w wins(011, rem=1)?
# |     |     wins(011, 1)             A na ruchu
# |     |     '-- A bierze 3: 3 >= 1 -> A WYGRYWA   memo[011] = True
# |     |     => A wygrywa, więc ruch 2 nie pomaga B
# |     '-- B bierze 3: 3 >= 3 -> B WYGRYWA         memo[001] = True
# |     => B wygrywa po ruchu 1, więc ruch 1 nie pomaga A
# |
# |-- A bierze 2 (2 < 4): czy B przegra w wins(010, rem=2)?
# |     wins(010, 2)                   B na ruchu
# |     |-- B bierze 1 (1 < 2): czy A przegra w wins(011, rem=1)?
# |     |     memo[011] = True  <-- Z PAMIĘCI, nie liczymy ponownie
# |     |     => ruch 1 nie pomaga B
# |     '-- B bierze 3: 3 >= 2 -> B WYGRYWA         memo[010] = True
# |     => ruch 2 nie pomaga A
# |
# '-- A bierze 3 (3 < 4): czy B przegra w wins(100, rem=1)?
#       wins(100, 1)                   B na ruchu
#       '-- B bierze 1: 1 >= 1 -> B WYGRYWA         memo[100] = True
#       => ruch 3 nie pomaga A
#
# Żaden ruch A nie zostawia B w przegranej, więc wins(000) = False.
# Stan 011 pojawia się dwa razy (ruchy 1,2 i 2,1) - za drugim razem z memo.




# Kod gdy można powtarzać
# def canIWinReuse(maxChoosableInteger: int, desiredTotal: int) -> bool:
    # if desiredTotal <= 0:
    #     return True
    # # dp[r] = True, jeśli gracz na ruchu wygra, gdy do celu brakuje r
    # dp = [False] * (desiredTotal + 1)
    # for r in range(1, desiredTotal + 1):
    #     for num in range(1, maxChoosableInteger + 1):
    #         # ruch kończy grę albo zostawia przeciwnika w przegranej
    #         if num >= r or not dp[r - num]:
    #             dp[r] = True
    #             break
    # return dp[desiredTotal]