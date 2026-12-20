class Solution(object):
    def subArrayRanges(self, nums):
        n = len(nums)
        def sum_subarray_extremes(is_max):
            stack = []  # stores indices
            total = 0
            for i in range(n + 1):
                cur = nums[i] if i < n else (float('inf') if is_max else float('-inf'))
                while stack:
                    top = stack[-1]
                    should_pop = (nums[top] <= cur) if is_max else (nums[top] >= cur)
                    if not should_pop:
                        break

                    stack.pop()
                    left_boundary = stack[-1] if stack else -1
                    left_count = top - left_boundary
                    right_count = i - top
                    total += nums[top] * left_count * right_count
                stack.append(i)
            return total
        return sum_subarray_extremes(True) - sum_subarray_extremes(False)