# Bisekcja O(n*log n + m*logm)
class Solution:
    def findTheDistanceValue(self, arr1: list[int], arr2: list[int], d: int) -> int:
        arr2.sort()
        result = len(arr1)

        def bisection(x):
            left, right = 0, len(arr2) - 1
            while left <= right:
                mid = (left + right) // 2
                if x > arr2[mid]:
                    left = mid + 1
                else:
                    right = mid - 1
            return left

        for num in arr1:
            pos = bisection(num)
            if (pos < len(arr2) and arr2[pos] - num <= d) or (pos - 1 >= 0 and num - arr2[pos-1] <= d):
                result -= 1
        
        return result


# Dwa wskaźniki O(n*log n + m*logm)
class Solution:
    def findTheDistanceValue(self, arr1: list[int], arr2: list[int], d: int) -> int:
        arr1.sort()
        arr2.sort()
        result = len(arr1)
        j = 0  # pierwszy indeks w arr2 z wartością >= num - d

        for num in arr1:
            while j < len(arr2) and arr2[j] < num - d:
                j += 1
            if j < len(arr2) and arr2[j] <= num + d:
                result -= 1

        return result


# Brute force
# class Solution:
#     def findTheDistanceValue(self, arr1: list[int], arr2: list[int], d: int) -> int:
#         result = len(arr1)
#         for n1 in arr1:
#             for n2 in arr2:
#                 if abs(n1 - n2) <= d:
#                     result -= 1
#                     break
#         return result



