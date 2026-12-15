class Solution:
    def lengthOfLastWord(self, s: str) -> int:
        i = len(s) - 1
        while i >= 0 and s[i] == " ":
            i -= 1
        length = 0
        while i >= 0 and s[i] != " ":
            length += 1
            i -= 1
        return length


# class Solution:
#     def lengthOfLastWord(self, s: str) -> int:
#         lis = []
#         word = ""
#         for i in range(len(s)):

#             if s[i] == " ":
#                 if len(word) != 0:
#                     lis.append(word)
#                     word = ""


#             elif i+1 == len(s):
#                 word += s[i]
#                 lis.append(word)

#             else:
#                 word += s[i]
#         return len(lis[-1])