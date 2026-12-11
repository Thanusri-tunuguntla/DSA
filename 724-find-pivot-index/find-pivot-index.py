class Solution:
    def pivotIndex(self, nums: list[int]) -> int:

        n = len(nums)
        p = [0] * n
        s = [0] * n

        for i in range(n):
            p[i] = p[i-1] + nums[i] if i > 0 else nums[i]

            j = n - 1 - i
            s[j] = s[j+1] + nums[j] if j < n-1 else nums[j]

        for i in range(n):
            left = p[i] - nums[i]
            right = s[i] - nums[i]

            if left == right:
                return i

        return -1
        