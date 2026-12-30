class Solution:
    def titleToNumber(self, columnTitle: str) -> int:
        if columnTitle == "":
            return 0
        return self.titleToNumber(columnTitle[:-1]) * 26 + (ord(columnTitle[-1]) - 64)