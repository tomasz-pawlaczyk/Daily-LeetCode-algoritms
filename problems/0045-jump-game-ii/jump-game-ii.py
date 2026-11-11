class Solution:
    def jump(self, nums: list[int]) -> int:
        jumps = 0
        current_end = 0
        furthest = 0

        for i in range(len(nums) - 1):
            furthest = max(furthest, i + nums[i])

            if i == current_end:
                jumps += 1
                current_end = furthest
                
        return jumps


            


# Dynamic programming
# class Solution:
#     def jump(self, nums: list[int]) -> int:
#         dp = [float('inf')] * len(nums)
#         dp[0] = 0
#         for i in range(0, len(nums)):
#             for index in range(i, min(i + nums[i] + 1, len(nums))):
#                 dp[index] = min(dp[index], dp[i] + 1)
            
#         return dp[-1]
        