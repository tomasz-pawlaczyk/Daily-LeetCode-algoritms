# DP
class Solution:
    def maximumSaleItems(self, items: list[list[int]], budget: int) -> int:
        # Złożoność: czas O(len(items)^2 + len(items) * budget * max_free),
        # pamięć O(budget)
        #
        # Kupno copies sztuk przedmiotu 'i' daje copies + min(copies, free_targets)
        # kopii, gdzie free_targets = liczba j != i z factor_i | factor_j.
        # Pierwsze free_targets sztuk warte 2, reszta warta 1 (kupowana na
        # najtańszym przedmiocie). Czyli plecak ograniczony: value = 2,
        # count=free_targets, a na końcu dokupujemy resztę budżetu.

        free_targets = [0] * len(items)
        for i in range(len(items)):
            for j in range(len(items)):
                if i != j and items[j][0] % items[i][0] == 0:
                    free_targets[i] += 1

        min_price = min(price for _, price in items)

        # WERSJA 2D
        # Oś OY (indeks y) = przedmioty, oś OX (indeks x) = budżet.
        # dp[y][x] = max kopii z pierwszych 'y' przedmiotów (z darmowymi) za <= 'x'
        #
        # dp = [[0] * (budget + 1) for _ in range(len(items) + 1)]
        #
        # for y in range(1, len(items) + 1):
        #     price = items[y - 1][1]
        #     count = free_targets[y - 1]
        #     value = 2
        #     for x in range(1, budget + 1):
        #         max_copies = min(count, x // price)
        #         # copies = 0 daje dp[y - 1][x], więc osobne "0 kopii" zbędne
        #         for copies in range(max_copies + 1):
        #             dp[y][x] = max(
        #                 dp[y][x],
        #                 dp[y - 1][x - copies * price] + copies * value,
        #             )
        #
        # return max(
        #     dp[len(items)][x] + (budget - x) // min_price
        #     for x in range(budget + 1)
        # )

        # WERSJA 1D (indeks 'y' skreślony, zostaje tylko oś budżetu)
        # dp[x] = max kopii z dotychczasowych przedmiotów (z darmowymi) za <= 'x'
        dp = [0] * (budget + 1)

        # przedmioty są zewnętrzną pętlą
        for y in range(len(items)):
            price = items[y][1]
            count = free_targets[y]
            value = 2

            # czytamy poprzedni wiersz (jak w 0/1), więc 'x' idzie malejąco:
            # komórki na lewo od 'x' są jeszcze sprzed tego przedmiotu
            for x in range(budget, price - 1, -1):
                max_copies = min(count, x // price)
                # dp[x] już trzyma wynik dla 0 kopii, więc copies od 1
                for copies in range(1, max_copies + 1):
                    dp[x] = max(dp[x], dp[x - copies * price] + copies * value)

        # reszta budżetu idzie na sztuki warte 1, kupowane na najtańszym
        return max(dp[x] + (budget - x) // min_price for x in range(budget + 1))





# Greedy approach + sortowanie
from collections import Counter
class Solution:
    def maximumSaleItems(self, items: List[List[int]], budget: int) -> int:
        # Zadanie: kupujesz sztuki (koszt 'price'), za budżet <= budget.
        # Każda kupiona sztuka przedmiotu 'i' daje 1 darmową sztukę przedmiotu 'j' 
        #
        # Pierwsze free_targets sztuk 'i' są warte 2, kolejne warte 1.
        # Sztuka warta 1 kosztuje najmniej na najtańszym przedmiocie, więc
        # podwójna sztuka opłaca się tylko gdy price < 2 * min_price.
        # Zachłannie: podwójne od najtańszej, resztę budżetu na najtańszy.
        #
        # Złożoność: czas O(M log M + len(items) log len(items)),
        # pamięć O(M), gdzie M = max factor (tu M <= len(items))
        # Sito: max_factor/1 + max_factor/2 + ... = max_factor * ln(max_factor)

        min_price = min(price for factor, price in items)
        max_factor = max(factor for factor, price in items)

        # factor_counts[factor] = ile przedmiotów ma dokładnie ten factor
        factor_counts = Counter(factor for factor, price in items)

        # multiples[factor] = ile przedmiotów ma factor będący jego wielokrotnością 
        # (liczy też sam przedmiot, stąd -1 niżej)
        multiples = {}
        for factor in factor_counts:
            total = 0
            for multiple in range(factor, max_factor + 1, factor):
                total += factor_counts.get(multiple, 0)
            multiples[factor] = total

        sorted_items = sorted(items, key=lambda item: item[1])
        result = 0
        for factor, price in sorted_items:
            if price >= 2 * min_price:
                break
            free_targets = multiples[factor] - 1
            copies = min(free_targets, budget // price)
            budget -= copies * price
            result += 2 * copies
            if copies < free_targets:
                break  # kolejne są nie tańsze, więc też się nie zmieszczą

        # reszta budżetu: sztuki warte 1 na najtańszym przedmiocie
        result += budget // min_price
        return result