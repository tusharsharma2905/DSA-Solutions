class Solution(object):
    def triangleNumber(self, nums):
        nums.sort()
        n = len(nums)
        total = 0
        for k in range(n - 1, 1, -1):
            left = 0
            right = k - 1
            while left < right:
                if nums[left] + nums[right] > nums[k]:
                    total += right - left
                    right -= 1
                else:
                    left += 1
        return total