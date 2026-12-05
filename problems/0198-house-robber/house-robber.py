class Solution:
    def rob(self, nums: list[int]) -> int:
        # dp[i] - najlepszy stan do domu 'i' włącznie
        dp = [0] * (len(nums) + 2)

        for i in range(2, len(nums) + 2):
            dp[i] = max(dp[i-1], dp[i-2] + nums[i-2])

        return dp[-1]

