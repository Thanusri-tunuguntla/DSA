class Solution:
    def fairCandySwap(self, aliceSizes: list[int], bobSizes: list[int]) -> list[int]:
        suma = sum(aliceSizes)
        sumb = sum(bobSizes)
        delta = (sumb - suma) // 2
        setb = set(bobSizes)
        for x in aliceSizes:
            if x + delta in setb:
                return [x, x + delta]
        