class Solution(object):
    def bulbSwitch(self, n):
        if n <= 0:
            return 0
        left, right = 1, n
        ans = 0
        while left <= right:
            mid = left + (right - left) // 2
            sq = mid * mid
            if sq <= n:
                ans = mid
                left = mid + 1
            else:
                right = mid - 1
        return ans