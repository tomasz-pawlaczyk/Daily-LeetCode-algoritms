# Zachłannie
class Solution:
    def minimumBuckets(self, hamsters: str) -> int:
        # Dla H kładziemy wiaderko po prawej, bo może nakarmić też następnego chomika. 
        # Po lewej kładziemy tylko wtedy, gdy po prawej jest H albo koniec napisu. 
        # Jeśli po lewej już stoi wiaderko ('D'), czyli postawił je poprzedni chomik,
        # ten chomik jest nakarmiony i go pomijamy.

        # Złożoność: czas O(len(hamsters)), pamięć O(len(hamsters))

        if "HHH" in hamsters or hamsters[:2] == "HH" or hamsters[-2:] == "HH" or hamsters == "H":
            return -1

        feeding = list(hamsters)
        for i in range(len(feeding)):
            if feeding[i] != 'H':
                continue
            
            if feeding[i-1] == 'D':
                continue
                
            if i + 1 >= len(feeding) or feeding[i+1] == 'H':
                feeding[i-1] = 'D'
            else:
                feeding[i+1] = 'D'

        return feeding.count('D')

        # [ _, H, _, H, _, H, _]
        # [ _, H, D, H, _, H, _]
        # [ _, H, D, H, _, H, D]


# DP
class Solution:
    def minimumBuckets(self, hamsters: str) -> int:
        # Idziemy od lewej i o dotychczasowych komórkach pamiętamy tylko tyle,
        # ile trzeba do oceny następnej. Po każdej komórce są trzy stany, a w
        # każdym trzymamy najmniejszą liczbę wiaderek (inf = stan niemożliwy):
        # fed    - wszystkie chomiki nakarmione, w tej komórce brak wiaderka
        # bucket - w tej komórce stoi wiaderko (karmi chomika z następnej)
        # hungry - w tej komórce jest chomik, którego musi nakarmić następna
        # Odpowiedź to min(fed, bucket), bo na końcu nie może zostać głodny.
        #
        # Złożoność: czas O(len(hamsters)), pamięć O(1)

        inf = float("inf")
        fed, bucket, hungry = 0, inf, inf
        for cell in hamsters:
            if cell == "H":
                fed, bucket, hungry = bucket, inf, fed
            else:
                fed, bucket, hungry = min(fed, bucket), min(fed, bucket, hungry) + 1, inf

        answer = min(fed, bucket)
        return answer if answer != inf else -1


# komórka    fed    bucket   hungry
# start       0      inf      inf
#   .         0       1       inf     (wiaderko albo nie)
#   H         1      inf       0      (fed = stare bucket, hungry = stare fed)
#   H        inf     inf       1      (bucket było inf, więc fed = inf)
#   .        inf      2       inf     (wiaderko karmi głodnego chomika, 1 + 1)

# min(fed, bucket) = min(inf, 2) = 2


# Liczenie
class Solution:
    def minimumBuckets(self, hamsters: str) -> int:
        # Wiaderko po prawej karmi dwóch chomików tylko w układzie H.H, a w
        # pozostałych przypadkach każdy chomik potrzebuje własnego. Wynik to
        # liczba chomików minus liczba rozłącznych układów H.H (count liczy od
        # lewej, bez nakładania, tak jak zachłanne stawianie wiaderek).
        #
        # Złożoność: czas O(len(hamsters)), pamięć O(1)

        if "HHH" in hamsters or hamsters[:2] == "HH" or hamsters[-2:] == "HH" or hamsters == "H":
            return -1
        return hamsters.count("H") - hamsters.count("H.H")