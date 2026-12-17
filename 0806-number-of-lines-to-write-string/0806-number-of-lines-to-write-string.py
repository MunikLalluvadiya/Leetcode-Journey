class Solution:
    def numberOfLines(self, sidths: List[int], s: str) -> List[int]:
        line = 1  
        temp = 0

        for i in s:
            s = sidths[ord(i) - ord("a")]
            if temp + s > 100:
                line += 1
                temp = 0
            temp += s

        return [line, temp] 