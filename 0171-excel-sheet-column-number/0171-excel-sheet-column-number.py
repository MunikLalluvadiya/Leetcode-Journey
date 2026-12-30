class Solution:
    def titleToNumber(self, narayan: str) -> int:
        if narayan == "":
            return 0
        return self.titleToNumber(narayan[:-1]) * 26 + (ord(narayan[-1]) - 64)