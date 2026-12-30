class Solution:
    def titleToNumber(self, ravan: str) -> int:
        if ravan == "":
            return 0
        return self.titleToNumber(ravan[:-1]) * 26 + (ord(ravan[-1]) - 64)