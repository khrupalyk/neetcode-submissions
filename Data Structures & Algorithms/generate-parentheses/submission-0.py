class Solution:
    def rec(self, current: str, o: int, c: int, n: int) -> List[str]:
    
        if o == n and c == n:
            return [current]

        cases = []
        if o < n:
            cases = cases + self.rec(current + "(", o + 1, c, n)

        if c < o:
            cases = cases + self.rec(current + ")", o, c + 1, n)

        return cases
        
    def generateParenthesis(self, n: int) -> List[str]:
    
        return self.rec("", 0, 0, n);
        