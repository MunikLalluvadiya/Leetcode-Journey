class Solution:
    def minimumSum(self, num: int) -> int:
        answer = []
        while num != 0:
            last = num % 10
            answer.append(last)
            num //= 10

        answer.sort()                           
        new1 = answer[0] * 10 + answer[2]          
        new2 = answer[1] * 10 + answer[3]       
        return new1 + new2