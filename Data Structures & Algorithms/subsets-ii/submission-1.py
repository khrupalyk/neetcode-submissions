class Solution:
    def back(self, nums: List[int], current: List[int]) -> List[List[int]]:
        if len(nums) == 0:
            return [current]

        included = self.back(nums[1:], current + [nums[0]])

        i = 1
        while i < len(nums) and nums[i] == nums[0]:
            i += 1

        excluded = self.back(nums[i:], current)

        return included + excluded

    def subsetsWithDup(self, nums: List[int]) -> List[List[int]]:
        return self.back(sorted(nums), [])