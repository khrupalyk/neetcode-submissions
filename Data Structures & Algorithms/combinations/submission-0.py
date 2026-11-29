class Solution:
    def b(self, r: List[int], curr: List[int], k: int) -> List[List[int]]:

        if len(curr) == k:
            return [curr]

        if len(r) < k - len(curr):
            return []
        
        return self.b(r[1:], curr + [r[0]], k) + self.b(r[1:], curr, k)
        

    def combine(self, n: int, k: int) -> List[List[int]]:
        return self.b(list(range(1, n + 1)), [], k)
        