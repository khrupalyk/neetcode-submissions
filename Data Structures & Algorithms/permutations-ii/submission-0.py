class Solution:


    def b(self, nums: List[int]) -> List[List[int]]:
        if len(nums) == 1:
            return [nums]
        if len(nums) == 0:
              return []

        results = []

        for index, i in enumerate(nums):
            if index > 0 and nums[index - 1] == i:
                continue

            results = results + [[i] + r for r in self.b(nums[:index] + nums[index + 1:])]

        return results        
    
    def permuteUnique(self, nums: List[int]) -> List[List[int]]:
        return self.b(sorted(nums))

        