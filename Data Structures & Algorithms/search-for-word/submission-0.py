class Solution:
    def exist(self, board: List[List[str]], word: str) -> bool:

        i = 0
        j = 0
        for i in range(0, len(board)):
            for j in range(0, len(board[i])):
                found = self.backtrack(board, i, j, word, set())
                if found:
                    return True 

        return False


    def backtrack(
        self,
        board: List[List[str]],
        i: int,
        j: int,
        restWord: str,
        visited: set[tuple[int, int]]
    ) -> bool:
        if len(restWord) == 0:
            return True

        if i < 0 or i >= len(board):
            return False

        if j < 0 or j >= len(board[i]):
            return False

        if (i, j) in visited:
            return False

        if board[i][j] == restWord[0]:
            visited.add((i, j))
            found = (
                self.backtrack(board, i+1, j, restWord[1:], visited) or
                self.backtrack(board, i-1, j, restWord[1:], visited) or
                self.backtrack(board, i, j+1, restWord[1:], visited) or
                self.backtrack(board, i, j-1, restWord[1:], visited)
            )

            visited.remove((i,j))
            return found

        return False