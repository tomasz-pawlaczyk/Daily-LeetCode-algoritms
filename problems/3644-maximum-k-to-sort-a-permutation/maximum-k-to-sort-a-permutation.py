class Solution:
    def sortPermutation(self, nums: list[int]) -> int:
        bit_and = -1
        for i in range(len(nums)):
            if nums[i] != i:
                bit_and &= nums[i]
        return 0 if bit_and == -1 else bit_and


# Trik z pośrednikiem A (A = AND wszystkich liczb stojących na złych miejscach):
# - Liczba o wartości A istnieje w tablicy i może się zamienić z KAŻDĄ liczbą v na
#   złym miejscu, bo A & v == A (bity A zawierają się w v).
# - Używamy A jak "pustego miejsca" przy sortowaniu:
#   1) A leży na pozycji p != A  -> zamień A z liczbą p (ona trafia na swoje miejsce,
#      A przesuwa się tam, gdzie ta liczba stała),
#   2) A leży na swojej pozycji, a tablica nie jest posortowana -> zamień A z dowolną
#      liczbą na złym miejscu i wróć do punktu 1.
# - Każda zamiana ma AND == A, więc k = A zawsze wystarcza; k > A jest niemożliwe,
#   bo któraś liczba na złym miejscu nie mogłaby się ruszyć.