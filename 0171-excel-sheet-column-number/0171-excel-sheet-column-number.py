class Solution:
    def titleToNumber(self, ramayan: str) -> int:
        if ramayan == "":
            return 0
        return self.titleToNumber(ramayan[:-1]) * 26 + (ord(ramayan[-1]) - 64)