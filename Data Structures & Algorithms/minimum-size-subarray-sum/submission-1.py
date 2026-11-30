class Solution:
    def minSubArrayLen(self, target: int, nums: List[int]) -> int:

        def counter(sum_count, left, right):
            shortest = float("inf")

            while right < len(nums) or sum_count >= target:
                if sum_count < target:
                    sum_count += nums[right]
                    right += 1
                else:
                    shortest = min(shortest, right - left)
                    sum_count -= nums[left]
                    left += 1

            if shortest == float("inf"):
                return 0
            else:
                return shortest

        return counter(0, 0, 0)