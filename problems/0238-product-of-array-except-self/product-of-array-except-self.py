# Wersja pierwsza (prefiksy i sufiksy w osobnych tablicach)
class Solution:
    def productExceptSelf(self, nums: list[int]) -> list[int]:
        # Tworzymy 2 tablice prefiksowe, gdzie 
        # element 'i' zawiera produkt wszystkich elementów do niego, ale bez niego
        # [24, 12,  8,  6]
        # [ 1,  2,  3,  4]
        # [ 1,  1,  2,  6]
        # [24, 12,  4,  1]

        left = [1] * len(nums)
        right = [1] * len(nums)

        for i in range(1, len(nums)):
            left[i] = left[i - 1] * nums[i - 1]
        for i in range(len(nums) - 2, -1, -1):
            right[i] = right[i + 1] * nums[i + 1]

        return [left[i] * right[i] for i in range(len(nums))]



# Optymalizacja pamięć stała
class Solution:
    def productExceptSelf(self, nums: list[int]) -> list[int]:
        result = [1] * len(nums)

        # iloczyn elementów na lewo od 'i'
        product = 1
        for i in range(1, len(nums)):
            product *= nums[i - 1]
            result[i] *= product

        # iloczyn elementów na prawo od 'i'
        product = 1
        for i in range(len(nums) - 2, -1, -1):
            product *= nums[i+1]
            result[i] *= product
        
        return result

        