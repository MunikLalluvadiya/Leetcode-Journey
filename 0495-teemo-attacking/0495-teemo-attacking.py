class Solution:
    def findPoisonedDuration(self, t: list[int], d: int) -> int:
        total = 0
        for i in range(len(t) - 1):
            gap = t[i + 1] - t[i]
            total += min(gap, d)
        return total + d