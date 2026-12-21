class Solution:
    def finalValueAfterOperations(self, operations: list[str]) -> int:
        return sum(-1 if "-" in i else 1 for i in operations)


        # X = 0
        # for i in operations:
        #     if i ==  "--X" or i == "X--" :
        #         X -= 1
        #     # elif i ==  "++X" or i == "X++" :
        #     else:
        #         X += 1
        # return(X)