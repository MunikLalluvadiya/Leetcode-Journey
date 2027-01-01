class Solution:
    def minimumSum(self, num: int) -> int:
        ans = []
        while num != 0:
            last = num % 10
            ans.append(last)
            num //= 10

        ans.sort()                           
        new1 = ans[0] * 10 + ans[2]          
        new2 = ans[1] * 10 + ans[3]       
        return new1 + new2