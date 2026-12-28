class Solution(object):
    def minLights(self, lights):
        n = len(lights)
        diff = [0] * (n + 1)
        for i, v in enumerate(lights):
            if v > 0:
                left = i - v if i - v > 0 else 0
                right = i + v if i + v < n - 1 else n - 1
                diff[left] += 1
                diff[right + 1] -= 1
        coverage = 0
        dark_len = 0
        added = 0
        for i in range(n):
            coverage += diff[i]
            if coverage == 0:
                dark_len += 1
            elif dark_len > 0:
                added += (dark_len + 2) // 3
                dark_len = 0
        if dark_len > 0:
            added += (dark_len + 2) // 3
        return added