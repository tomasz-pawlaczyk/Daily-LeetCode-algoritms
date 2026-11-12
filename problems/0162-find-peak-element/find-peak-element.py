class Solution:
    def findPeakElement(self, nums: list[int]) -> int:
        left, right = 0, len(nums) - 1

        while left < right:
            mid = (left + right) // 2
            if nums[mid] < nums[mid+1]:
                left = mid + 1
            else:
                right = mid

        return left

# ZASADA
# Kluczowa zmiana to przestawienie pytania. 
# Przy standardowej bisekcji pytasz “gdzie jest szukana wartość?”, i dlatego 
# wydaje się, że potrzebujesz posortowanej tablicy. W tym zadaniu 
# (i w większości nietypowych) właściwe pytanie to: co mogę wyrzucić po jednym 
# sprawdzeniu i mieć pewność, że odpowiedź nadal jest w tym, co zostało?


# Niezmiennik: w [left, right] na pewno jest szczyt

# WIZUALIZACJA
# nums = [1, 3, 2, 5, 4, 1, 9, 2]

# Krok 1: left=0, right=7, mid=3
#  9 |                  ██
#  8 |                  ██
#  7 |                  ██
#  6 |                  ██
#  5 |         ██       ██
#  4 |         ██ ██    ██
#  3 |   ██    ██ ██    ██
#  2 |   ██ ██ ██ ██    ██ ██
#  1 |██ ██ ██ ██ ██ ██ ██ ██
#    +------------------------
#     0  1  2  3  4  5  6  7
#     L        M           R
# nums[3]=5 > nums[4]=4  (maleje)  -> right = 3

# Krok 2: left=0, right=3, mid=1
#  9 |                  ░░
#  8 |                  ░░
#  7 |                  ░░
#  6 |                  ░░
#  5 |         ██       ░░
#  4 |         ██ ░░    ░░
#  3 |   ██    ██ ░░    ░░
#  2 |   ██ ██ ██ ░░    ░░ ░░
#  1 |██ ██ ██ ██ ░░ ░░ ░░ ░░
#    +------------------------
#     0  1  2  3  4  5  6  7
#     L  M     R
# nums[1]=3 > nums[2]=2  (maleje)  -> right = 1

# Krok 3: left=0, right=1, mid=0
#  5 |         ░░       ░░
#  4 |         ░░ ░░    ░░
#  3 |   ██    ░░ ░░    ░░
#  2 |   ██ ░░ ░░ ░░    ░░ ░░
#  1 |██ ██ ░░ ░░ ░░ ░░ ░░ ░░
#    +------------------------
#     0  1  2  3  4  5  6  7
#     LM R
# nums[0]=1 < nums[1]=3  (rośnie)  -> left = 1