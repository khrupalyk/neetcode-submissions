class Solution:
    def subsets(self, nums: List[int]) -> List[List[int]]:
        res = []
        subs = []

        def b(i):
            if i == len(nums):
                res.append(subs.copy())
                return

            subs.append(nums[i])
            b(i + 1)
            subs.pop()
            b(i + 1)

        b(0)
        return res