class Solution(object):
    def exist(self, board, word):
        if not word:
            return True
        rows = len(board)
        cols = len(board[0])
        board_counts = {}
        for r in range(rows):
            for c in range(cols):
                ch = board[r][c]
                board_counts[ch] = board_counts.get(ch, 0) + 1
        word_counts = {}
        for ch in word:
            word_counts[ch] = word_counts.get(ch, 0) + 1
            if word_counts[ch] > board_counts.get(ch, 0):
                return False
                
        directions = ((-1, 0), (1, 0), (0, -1), (0, 1))
        word_len = len(word)
        def dfs(r, c, idx):
            if idx == word_len - 1:
                return True

            saved = board[r][c]
            board[r][c] = "#"  
            next_ch = word[idx + 1]
            for dr, dc in directions:
                nr, nc = r + dr, c + dc
                if 0 <= nr < rows and 0 <= nc < cols and board[nr][nc] == next_ch:
                    if dfs(nr, nc, idx + 1):
                        board[r][c] = saved
                        return True
            board[r][c] = saved  
            return False

        for r in range(rows):
            for c in range(cols):
                if board[r][c] == word[0] and dfs(r, c, 0):
                    return True

        return False