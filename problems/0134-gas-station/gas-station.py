# Złożoność O(2n) bo maksymalnie wykonamy 2 okrążenia
# Nieudane próby to rozłączne przedziały

# Po porażce na stacji f żaden start z przedziału (s, f] też nie zadziała, więc skaczemy od razu na f+1.
class Solution:
    def canCompleteCircuit(self, gas: list[int], cost: list[int]) -> int:
        n = len(gas)
        start = 0
        while start < n:
            bilans = 0
            i = start
            counter = 0
            while True:
                if counter == n:
                    return start
                bilans += gas[i % n]
                bilans -= cost[i % n]

                i += 1
                counter += 1
                if bilans < 0:
                    break
            start += counter
        return -1

# Wzorcowe O(n) - jedno przejście
class Solution:
    def canCompleteCircuit(self, gas: list[int], cost: list[int]) -> int:
        if sum(gas) < sum(cost):
            return -1

        start = 0
        tank = 0 
        for i in range(len(gas)):
            tank += gas[i] - cost[i]
            if tank < 0:
                start = i + 1
                tank = 0

        return start

# Jeśli sum(gas) >= sum(cost), rozwiązanie istnieje (z gwarancją jednoznaczności z treści), 
# i jest nim start po ostatnim resecie. Od niego do końca tablicy bilans nigdy nie spada poniżej zera 
# (inaczej byłby kolejny reset). Pozostałe stacje (przed start) mają łącznie bilans ujemny albo zerowy, 
# a skoro całość ma bilans nieujemny, to nadwyżka z końcówki pokrywa ten niedobór po przejściu przez początek tablicy.