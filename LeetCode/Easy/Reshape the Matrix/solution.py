class Solution(object):
    def matrixReshape(self, mat, r, c):
        m = len(mat)
        n = len(mat[0])
        if m * n != r * c:
            return mat
        res = [[0] * c for _ in range(r)]
        total = m * n
        for idx in range(total):
            res[idx // c][idx % c] = mat[idx // n][idx % n]
        return res