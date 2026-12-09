class Solution(object):
    def countNegatives(self, grid):
        rows = len(grid)
        cols = len(grid[0])
        r = 0
        c = cols - 1
        neg_count = 0
        while r < rows and c >= 0:
            if grid[r][c] < 0:
                neg_count += rows - r
                c -= 1
            else:
                r += 1
        return neg_count