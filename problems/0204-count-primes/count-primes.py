# Sito erastotenesa
class Solution:
    def countPrimes(self, n: int) -> int:
        if n == 0 or n == 1:
            return 0

        sieve = [1] * n
        sieve[0], sieve[1] = 0, 0

        i = 2
        while i * i <= n:
            if sieve[i] == 1:
                for j in range(i*i, n, i):
                    sieve[j] = 0
            i += 1

        return sum(sieve)



# Wolne, niedobre
# class Solution:
#     def countPrimes(self, n: int) -> int:

#         def is_prime(x):
#             i = 2
#             while i*i <= x:
#                 if x % i == 0:
#                     return False
#                 i += 1
#             return True
            
#         counter = 0
#         for i in range(2, n):
#             if is_prime(i):
#                 counter += 1
        
#         return counter