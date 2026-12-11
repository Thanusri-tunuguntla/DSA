class Solution:
    def subarraySum(self, nums: list[int], k: int) -> int:
        mapp = {0: 1}
        s = 0
        c = 0
        for i in range(len(nums)):
            s += nums[i]
            if s-k in mapp:
                c += mapp[s-k]
            mapp[s] = mapp.get(s, 0) + 1
        return c
