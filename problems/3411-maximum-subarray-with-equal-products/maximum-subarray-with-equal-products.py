# Sliding window
# Czas O(n * sqrt(M)) - M to największa wartość
# Pamięć O(P), gdzie P to liczba różnych liczb pierwszych nieprzekraczających M.
class Solution:
    def maxLength(self, nums: List[int]) -> int:
        def prime_factors(x):
            factors = set()
            i = 2
            while i * i <= x:
                if x % i == 0:
                    factors.add(i)
                    while x % i == 0:
                        x //= i
                i += 1
            if x > 1:  # został ostatni czynnik pierwszy
                factors.add(x)
            return factors

        window_primes = set()  # czynniki pierwsze elementów w oknie
        max_len = 2            # każda para jest poprawna (n >= 2)
        left = 0

        for right in range(len(nums)):
            new_primes = prime_factors(nums[right])
            # zwężamy okno, dopóki nowy element ma wspólny czynnik z oknem
            while window_primes & new_primes:  # operator & zwraca część wspólną zbiorów
                window_primes -= prime_factors(nums[left])
                left += 1
            window_primes |= new_primes  # poszerzamy zbiór o nowe czynniki
            max_len = max(max_len, right - left + 1)

        return max_len


# To samo, ale zapisane z większą gracją
class Solution:
    def maxLength(self, nums: list[int]) -> int:
        best, left, product = 2, 0, 1
        for right, x in enumerate(nums):
            while gcd(product, x) > 1:
                product //= nums[left]
                left += 1
            product *= x
            best = max(best, right - left + 1)
        return best



# Brute force z małą optymalizacją, że nie liczymy GCD i LCM od zera, tylko rozszerzamy
# Czas: O(n^2 logM). Pamięć: O(1). M - to największa liczba 
from math import gcd, lcm
class Solution:
    def maxLength(self, nums: List[int]) -> int:
        n = len(nums)
        max_len = 0
        for left in range(n):
            prod, g, l = 1, 0, 1   # gcd(0, x) = x, lcm(1, x) = x
            for right in range(left, n):
                x = nums[right]
                prod *= x
                g = gcd(g, x)
                l = lcm(l, x)
                if prod == l * g:
                    max_len = max(max_len, right - left + 1)
        return max_len