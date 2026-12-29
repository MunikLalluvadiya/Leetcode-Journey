class Solution:
    def smallestEvenMultiple(self, n: int) -> int:
        return n if n%2 == 0 else n*2
        # if n % 2 == 0:
        #     return n
        # else:
        #     return n*2