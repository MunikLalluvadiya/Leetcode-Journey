class Solution:
    def minimumSum(self, num: int) -> int:
        ksksksksks = []
        while num != 0:
            last = num % 10
            ksksksksks.append(last)
            num //= 10

        ksksksksks.sort()                           
        new1 = ksksksksks[0] * 10 + ksksksksks[2]          
        new2 = ksksksksks[1] * 10 + ksksksksks[3]       
        return new1 + new2