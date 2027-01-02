class Solution:
    def sumCounts(self, nums: List[int]) -> int:
        n = len(nums)
        ans = 0

        for A in range(n):
            seen = set()

            for B in range(A, n):
                seen.add(nums[B])
                ans += len(seen) ** 2

        return ans