class Solution:
    def smallestEvenMultiple(self, num: int) -> int:
        return num if num%2 == 0 else num*2