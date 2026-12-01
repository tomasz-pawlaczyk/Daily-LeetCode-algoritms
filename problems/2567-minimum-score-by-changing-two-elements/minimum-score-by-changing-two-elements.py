class Solution:
    def minimizeSum(self, nums: List[int]) -> int:
        nums.sort()
        # low score = 0 (dwie zmiany ustawiają duplikat), liczy się tylko max - min
        return min(
            nums[-1] - nums[2],   # usuwamy dwa najmniejsze
            nums[-2] - nums[1],   # usuwamy najmniejszy i największy
            nums[-3] - nums[0],   # usuwamy dwa największe
        )


# [9, 27, 33, 59, 81]
# [9, 27, 33, 59, X]
# [9, 27, 33, X, X]

# [1, 4, 5, 6, 10]
# [1, 4, 5, 6, X]
# [X, 4, 5, 6, X]