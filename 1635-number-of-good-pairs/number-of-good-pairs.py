class Solution:
    def numIdenticalPairs(self, nums: list[int]) -> int:
        c = 0
        i = 0

        while i < len(nums):
            for j in range(i+1, len(nums)):
                if nums[i] == nums[j]:
                    c += 1
            i += 1

        return c

        