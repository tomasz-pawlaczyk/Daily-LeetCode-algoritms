# Czas O(n^2 + n * budget). Pamięć O(n * budget)
class Solution:
    def maximumSaleItems(self, items: List[List[int]], budget: int) -> int:
        n = len(items)

        # przygotowanie bonusów 
        bonuses = [0] * (n + 1)
        for i in range(n):
            for j in range(n):
                if i == j:
                    continue
                if items[j][0] % items[i][0] == 0:
                    bonuses[i+1] += 1

        # dp[y][x] = max kopii z pierwszych x przedmiotów, każdy kupiony max raz
        dp = [[0] * (len(items) + 1) for _ in range(budget + 1)]

        # Tabela wybiera, które typy przedmiotów kupić choć raz (tam liczy się bonus raz), 
        # a końcówka zamienia pozostałe pieniądze na zwykłe kopie najtańszego przedmiotu 
        # (tam bonusu nie ma wcale).
        # W ten sposób sprowadzamy problem do 0/1 knapsack, 
        # a następnie uzupełniamy najtańszym przedmiotem
        
        for y in range(1, budget + 1):
            for x in range(1, len(items) + 1):
                current_cost = items[x-1][1]
                current_budget = y
                bonus = bonuses[x]
                if current_cost <= current_budget:
                    dp[y][x] = max(dp[y-current_cost][x-1] + 1 + bonus, dp[y][x-1])
                else:
                    dp[y][x] = dp[y][x-1]
        
        # resztę budżetu wydajemy na zwykłe kopie najtańszego przedmiotu
        min_price = min(price for _, price in items)
        return max(dp[y][n] + (budget - y) // min_price for y in range(budget + 1))


# To samo w wersji 1D
# Czas O(n^2 + n * budget). Pamięć O(budget)
class Solution:
    def maximumSaleItems(self, items: List[List[int]], budget: int) -> int:
        n = len(items)

        # przygotowanie bonusów 
        bonuses = [0] * (n + 1)
        for i in range(n):
            for j in range(n):
                if i == j:
                    continue
                if items[j][0] % items[i][0] == 0:
                    bonuses[i+1] += 1

        dp = [0] * (budget + 1)
        
        # Zmieniona kolejność pętli
        # Wynika to z tego, że dp zależy tylko od 'y'
        # Dodatkowe zewnętrzne iteracje dla pewności
        for x in range(1, len(items) + 1):
            current_cost = items[x-1][1]
            bonus = bonuses[x]
            for y in range(budget, -1, -1):
                current_budget = y
                if current_cost <= current_budget:
                    dp[y] = max(dp[y-current_cost] + 1 + bonus, dp[y])
                else:
                    dp[y] = dp[y]
        
        min_price = min(price for _, price in items)
        return max(dp[y] + (budget - y) // min_price for y in range(1, budget + 1))


