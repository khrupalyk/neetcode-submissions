class Solution:
    def permute(self, nums: List[int]) -> List[List[int]]:
        if len(nums) == 0:
            return []
        if len(nums) == 1:
            return [nums]
        head, *tail = nums
        result = []
        for perm in self.permute(tail):
            for i in range(len(perm) + 1):
                result.append(perm[:i] + [head] + perm[i:])
        return result