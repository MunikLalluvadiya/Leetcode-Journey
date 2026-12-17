class Solution:
    def numberOfLines(self, widths: List[int], s: str) -> List[int]:
        line = 1  
        temp = 0

        for i in s:
            w = widths[ord(i) - ord("a")]
            if temp + w > 100:
                line += 1
                temp = 0
            temp += w

        return [line, temp] 