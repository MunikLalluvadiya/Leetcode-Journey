class Solution:
    def reverse(self, x: int) -> int:
        sign = -1 if x < 0 else 1
        x = abs(x)
        o = 0

        limit = 2**31 if sign == -1 else 2**31 - 1

        while x > 0:
            last = x % 10
            x = x // 10

            if o > limit // 10 or (o == limit // 10 and last > limit % 10):
                return 0

            o = o * 10 + last

        return sign * o