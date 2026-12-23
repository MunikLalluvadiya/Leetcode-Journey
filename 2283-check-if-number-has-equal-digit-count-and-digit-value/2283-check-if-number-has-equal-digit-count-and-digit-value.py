class Solution:
    def digitCount(self, k: str) -> bool:
        for i in range(len(k)):
            if k.count(str(i)) == int(k[i]):
                pass
            else:
                return(False)
        return(True) 