class Solution:
    def minimumSum(self, num: int) -> int:
        ans = []
        while num != 0:
            last = num % 10
            ans.append(last)
            num //= 10

        ans.sort()                              # chhote digits pehle
        new1 = ans[0] * 10 + ans[2]             # sabse chhota tens, teesra ones
        new2 = ans[1] * 10 + ans[3]             # doosra tens, sabse bada ones
        return new1 + new2