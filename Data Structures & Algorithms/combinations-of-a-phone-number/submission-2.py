class Solution:

    def b(self, pair: str, leftc: List[str]) -> List[str]:

        if len(leftc) == 0:
            return list(pair)

        res = []

        for c in pair:
            perms = self.b(leftc[0], leftc[1:])
            for i in perms:
                res = res + [c + i]
                 
        return res


    def letterCombinations(self, digits: str) -> List[str]:

        di = {
            2: 'abc', 
            3: 'def', 
            4: 'ghi', 
            5: 'jkl', 
            6: 'mno',
            7: 'pqrs', 
            8: 'tuv', 
            9: 'wxyz'
        }

        arr = []
        for i in digits:
            arr.append(di[int(i)])
        if not arr:
                return []
        return self.b(arr[0], arr[1:])