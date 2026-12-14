class Solution:
    def nextGreaterElement(self, nums1: list[int], nums2: list[int]) -> list[int]:
        stk = []
        hm = {}


        for num in nums2:
            while stk and stk[-1] < num:
                small = stk.pop()
                hm[small] = num

            stk.append(num)


        for i in range(len(nums1)):
            nums1[i] = hm.get(nums1[i], -1)


        return nums1

        