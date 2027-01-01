class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        take = set()
        for i in nums:
            if i in take:
                return True
            take.add(i)
        return False