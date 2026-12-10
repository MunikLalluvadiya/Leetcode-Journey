class Solution:
    def plusOne(self, digits: list[int]) -> list[int]:
            res = []
            digits[-1]+=1
            # print(digits)

            carry = 0
            for i in digits[::-1]:
                if i == 10:
                    i = 0 
                    carry = 1
                    res.append(i)
                else:
                    i += carry
                    carry = 0   # temp
                    if i == 10:
                        i = 0 
                        carry = 1
                        res.append(i)
                    else:
                        res.append(i)
            if carry > 0:
                res.append(carry)
            
            # for revrce
            res2 = []
            for r in res[::-1]:
                res2.append(r)

            return res2
        