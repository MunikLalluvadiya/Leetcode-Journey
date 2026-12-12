class Solution:
    def removeStars(self, s: str) -> str:
        o = ""
        for i in s:
            if i == "*":
                o = o[:-1]
            else:
                o += i
        return o
        