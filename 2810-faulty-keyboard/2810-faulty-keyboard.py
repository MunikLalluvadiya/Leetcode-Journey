class Solution:
    def finalString(self, s: str) -> str:
        Result = ""
        for i in s:
            if i == "i":
                Result = Result[::-1]
            else:
                Result += i
        return Result