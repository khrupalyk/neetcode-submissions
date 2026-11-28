class Solution:
    def exist(self, board: List[List[str]], word: str) -> bool:

        i = 0
        j = 0
        for i in range(0, len(board)):
            for j in range(0, len(board[i])):
                found = self.backtrack(board, i, j, word)
                if found:
                    return True 

        return False


    def backtrack(
        self,
        board: List[List[str]],
        i: int,
        j: int,
        restWord: str
    ) -> bool:
        if len(restWord) == 0:
            return True

        if i < 0 or i >= len(board):
            return False

        if j < 0 or j >= len(board[i]):
            return False

        if board[i][j] == "#":
            return False

        if board[i][j] == restWord[0]:

            original = board[i][j]
            board[i][j] = "#"

            found = (
                self.backtrack(board, i+1, j, restWord[1:]) or
                self.backtrack(board, i-1, j, restWord[1:]) or
                self.backtrack(board, i, j+1, restWord[1:]) or
                self.backtrack(board, i, j-1, restWord[1:])
            )

            board[i][j] = original
            return found

        return False