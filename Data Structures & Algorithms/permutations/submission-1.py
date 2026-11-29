class Solution:


    def b(self, nums: List[int]) -> List[List[int]]:
        if len(nums) == 1:
            return [nums]
        if len(nums) == 0:
              return []

        results = []

        for i in nums: 
            results = results + [[i] + r for r in self.b([x for x in nums if x != i])]

        return results        

    def permute(self, nums: List[int]) -> List[List[int]]:
        return self.b(nums)