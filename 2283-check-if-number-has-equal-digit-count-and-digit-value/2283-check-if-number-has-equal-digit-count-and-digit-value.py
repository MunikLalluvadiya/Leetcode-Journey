class Solution:
    def digitCount(self, m: str) -> bool:
        for i in range(len(m)):
            if m.count(str(i)) == int(m[i]):
                pass
            else:
                return(False)
        return(True) 