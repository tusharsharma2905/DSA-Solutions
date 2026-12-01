class Solution(object):
    def intersection(self, nums):
        n = len(nums)
        count = [0] * 1001
        for arr in nums:
            for val in arr:
                count[val] += 1
                
        return [x for x in range(1, 1001) if count[x] == n]