class Solution:
    def digitCount(self, s: str) -> bool:
        for i in range(len(s)):
            if s.count(str(i)) == int(s[i]):
                pass
            else:
                return(False)
        return(True) 