class Solution:
    def findKthLargest(self, nums: list[int], k: int) -> int:
        heap = []
        for i in range(len(nums)):
            heapq.heappush(heap, -nums[i])
        while k-1 > 0:
            heapq.heappop(heap)
            k -= 1
        return -heap[0]
        