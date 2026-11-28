class Solution:

    def back(self, nums: List[int], current: List[int]) -> List[List[int]]:
        if len(nums) == 0:
            return [current]
        result = []
        
        result = self.back(nums[1:], current + [nums[0]]) + self.back(nums[1:], current)

        return result



    def subsets(self, nums: List[int]) -> List[List[int]]:
        
        return self.back(nums, [])
        