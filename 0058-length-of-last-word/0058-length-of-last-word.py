class Solution:
    def lengthOfLastWord(self, s: str) -> int:
        lis = []
        word = ""
        for i in range(len(s)):

            if s[i] == " ":
                if len(word) != 0:
                    lis.append(word)
                    word = ""


            elif i+1 == len(s):
                word += s[i]
                lis.append(word)

            else:
                word += s[i]
        return len(lis[-1])