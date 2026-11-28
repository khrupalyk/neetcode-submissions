class Solution:
    def combinationSum(self, nums: List[int], target: int) -> List[List[int]]:
        res = []
        subs = []

        def backtrack(i, total):
            if total == target:
                res.append(subs.copy())
                return
            if sum(subs) > target:
                return
            if len(nums) == i:
                return

            subs.append(nums[i])
            backtrack(i, total + nums[i])
            subs.pop()
            backtrack(i+1, total)

        backtrack(0, 0)
        return res