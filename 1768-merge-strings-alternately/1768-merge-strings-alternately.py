class Solution:
    def mergeAlternately(self, word1: str, word2: str) -> str:
        Res_Str = ""
        for i in range(max(len(word1),len(word2))):
            if len(word1) < i+1:
                pass
            else:
                Res_Str += word1[i] 
            if len(word2) < i+1:
                pass
            else:
                Res_Str += word2[i]
        return(Res_Str)