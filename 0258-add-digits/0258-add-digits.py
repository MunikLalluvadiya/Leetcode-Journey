class Solution:
    def addDigits(self, num: int) -> int:
        def last_num(X):
            return X%10

        total = num            # CHANGE 1: pehle se value (aur `sum` ka naam `total`)

        while num > 9:         # CHANGE 2: condition num par, aur `>` 9
            total = 0
            x = str(num)
            for i in range(len(x)):
                if num > 9:
                    last = last_num(num)
                    total += last
                    num //= 10

                else:
                    total += num
            num = total

        return(total)