# Złożoności: O(n^2), O(n)
class Solution:
    def lengthOfLIS(self, nums: list[int]) -> int:
        # dp[i] - najdłuższy podciąg rosnący kończączy się na pozycji 'i' 
        dp = [1] * len(nums)

        for i in range(1, len(nums)):
            for j in range(i):
                if nums[j] < nums[i]:
                    dp[i] = max(dp[i], dp[j] + 1)

        return max(dp)


# Złożoności: O(n * logn), O(n)
class Solution:
    def lengthOfLIS(self, nums: list[int]) -> int:
        # dp[k] - dla danej długości 'k', jaki jest najmniejszy koniec przedziału
        dp = [-float('inf')]  

        def bisection(x):
            left, right = 0, len(dp)-1
            while left <= right:
                mid = (left + right) // 2
                if x > dp[mid]:
                    left = mid + 1
                else:
                    right = mid - 1
            return left
            
        for num in nums:
            if num > dp[-1]: 
                dp.append(num)
            else:
                position = bisection(num)
                dp[position] = num

        return len(dp) - 1

# --- LUB ---

class Solution:
    def lengthOfLIS(self, nums: list[int]) -> int:
        # dp[k] - dla danej długości 'k', jaki jest najmniejszy koniec przedziału
        dp = []  

        def bisection(x):
            left, right = 0, len(dp)-1
            while left <= right:
                mid = (left + right) // 2
                if x > dp[mid]:
                    left = mid + 1
                else:
                    right = mid - 1
            return left
            
        for num in nums:
            position = bisection(num)
            if position == len(dp): 
                dp.append(num)
            else:
                dp[position] = num

        return len(dp)


