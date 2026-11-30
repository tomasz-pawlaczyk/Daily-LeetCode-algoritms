# Wzorcowa, która pomija liczby mające poprzednika
class Solution:
    def longestConsecutive(self, nums: list[int]) -> int:
        liczby = set(nums)
        best = 0

        for num in liczby:
            if num - 1 not in liczby:  # num jest początkiem ciągu
                length = 1
                while num + length in liczby:
                    length += 1
                best = max(best, length)

        return best



# Moja przed wzorcową
# class Solution:
#     def longestConsecutive(self, nums: list[int]) -> int:
#         if len(nums) <= 1:
#             return len(nums)

#         slownik = {num : 0 for num in nums}  
#         # zapisuje kolejność licząc go jako największy, czyli ostatni to 1
#         result = 1

#         def check(x, counter):
#             if x not in slownik:
#                 return 0
            
#             if x in slownik:
#                 if slownik[x] == 0:
#                     slownik[x] = check(x + 1, counter + 1) + 1
#                 return slownik[x]
                              
#         for num in nums:
#             count = check(num, 1)
#             result = max(result, count)

#         return result

        
