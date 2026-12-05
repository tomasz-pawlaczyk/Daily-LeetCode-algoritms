# Złożoność: czas O(len(nums)^2), pamięć O(len(nums)^2)
class Solution:
    def predictTheWinner(self, nums: list[int]) -> bool:
        # memo[(left, right)] = przewaga gracza na ruchu na nums[left..right]
        memo = {}

        def advantage(left: int, right: int) -> int:
            if left == right:
                return nums[left]  # został jeden element, bierzesz go
            if (left, right) in memo:
                return memo[(left, right)]

            # biorę lewy: +nums[left], przeciwnik jest na ruchu w [left+1, right]
            take_left = nums[left] - advantage(left + 1, right)
            # biorę prawy: +nums[right], przeciwnik jest na ruchu w [left, right-1]
            take_right = nums[right] - advantage(left, right - 1)

            memo[(left, right)] = max(take_left, take_right)
            return memo[(left, right)]

        return advantage(0, len(nums) - 1) >= 0


# LOGIKA OD ZERA
#
# 1. Stan. W każdej turze zabierasz element z lewego albo prawego końca, więc
# z tablicy zawsze zostaje spójny fragment oryginalnej tablicy. Opisujesz go
# dwiema liczbami: left i right (indeksy końców). Nie musisz pamiętać, kto ma
# ruch, jeśli wartość stanu zdefiniujesz z punktu widzenia gracza, który ma w
# nim ruch.
#
# 2. Wartość stanu. advantage(left, right) to: o ile punktów więcej niż
# przeciwnik zdobędzie gracz na ruchu na fragmencie nums[left..right], jeśli
# obaj grają najlepiej. Zapisujemy różnicę, a nie osobne wyniki graczy, bo
# ocena ruchu to "ile zyskuję teraz minus ile przeciwnik wyciągnie później",
# a to jest jedna liczba. W "Can I Win" stan zwracał True / False (czy
# wygrywam), a tu potrzebujesz liczby, bo remis ma liczyć się jako wygrana
# gracza 1, a przeciwnik ma maksymalizować swoją przewagę, nie samo
# zwycięstwo.
#
# 3. Przejście. Gracz na ruchu ma dwie opcje:
#
# Bierze lewy element: zyskuje nums[left], a przeciwnik zaczyna fragment
# [left + 1, right] i uzyskuje tam swoją najlepszą przewagę
# advantage(left + 1, right). Moja przewaga w tym ruchu to
# nums[left] - advantage(left + 1, right). Minus bierze się stąd, że to, co
# zdobywa przeciwnik, odejmuje się od mojej przewagi.
# Bierze prawy element: analogicznie
# nums[right] - advantage(left, right - 1).
#
# Wybierasz większą z dwóch liczb (max).
#
# 4. Baza. Gdy left == right, został jeden element: gracz na ruchu go
# zabiera, a przeciwnikowi nic nie zostaje, więc wartość to nums[left].
#
# 5. Odpowiedź. Całą grę zaczyna gracz 1 na fragmencie [0, len(nums) - 1].
# Wygrywa (lub remisuje), gdy jego przewaga jest >= 0.
#
# 6. Po co zapamiętywanie. Ten sam fragment pojawia się w wielu gałęziach gry
# (np. [5] dojdzie i z [1, 5], i z [5, 2]). Bez pamięci liczysz go
# wielokrotnie i wychodzi O(2^n). Ze słownikiem każdy fragment liczysz raz.