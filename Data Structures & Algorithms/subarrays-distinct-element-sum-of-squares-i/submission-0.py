class Solution:
    def sumCounts(self, nums: List[int]) -> int:
        return sum(
            len(set(nums[A:B])) ** 2
            for A in range(len(nums))
            for B in range(A + 1, len(nums) + 1)
        )