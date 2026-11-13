# Wzorcowe
class Solution:
    def longestMonotonicSubarray(self, nums: List[int]) -> int:
        inc = dec = 1
        best = 1

        for i in range(1, len(nums)):
            if nums[i] > nums[i - 1]:
                inc += 1
                dec = 1
            elif nums[i] < nums[i - 1]:
                dec += 1
                inc = 1
            else:
                inc = dec = 1

            best = max(best, inc, dec)

        return best



# Moje, dość długie
class Solution:
    def longestMonotonicSubarray(self, nums: List[int]) -> int:
        n = len(nums)
        if n <= 1:
            return n
        
        grows = 1
        if nums[0] > nums[1]:
            grows = -1
        elif nums[0] == nums[1]:
            grows = 0

        maksimum = 1
        current = 1

        for i in range(0, n-1):
            a, b = nums[i], nums[i+1]

            if a < b:
                if grows == 1:
                    current += 1
                else:                    
                    current = 2
            elif a > b:
                if grows == -1:
                    current += 1
                else:                    
                    current = 2
            else:
                current = 1
            
            maksimum = max(maksimum, current)

            if a < b:
                grows = 1
            elif a > b:
                grows = -1
            elif a == b:
                grows = 0

        return maksimum

                    

        