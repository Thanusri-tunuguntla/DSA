
import heapq

class Solution:
    def lastStoneWeight(self, stones: list[int]) -> int:
        heap = []

        for i in range(len(stones)):
            heapq.heappush(heap, -stones[i])

        while len(heap) > 1:
            a = heapq.heappop(heap)
            b = heapq.heappop(heap)

            if a != b:
                heapq.heappush(heap, a-b)

        if heap:
            return -heap[0]

        return 0