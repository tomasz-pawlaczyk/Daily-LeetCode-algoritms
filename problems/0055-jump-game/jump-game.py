class Solution:
    def canJump(self, nums: list[int]) -> bool:
        furthest = 0
        for i in range(len(nums)):
            if i > furthest:
                break

            furthest = max(furthest, i + nums[i])

            if furthest >= len(nums) - 1:
                return True

        return False




# Wersja z listą
# class Solution:
#     def canJump(self, nums: list[int]) -> bool:
#         n = len(nums)
#         visited = [0] * n
        
#         def visit(index):
#             if index + nums[index] >= n - 1:
#                 visited[-1] = 1
#                 return 

#             for i in range(min(index + nums[index], n-2), index, -1):
#                 if visited[i] == 0:
#                     visit(i)
#             visited[index] = 1
                
#         visit(0)
#         return bool(visited[-1])


        