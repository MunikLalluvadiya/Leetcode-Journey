class Solution:
    def numberOfLines(self, widths: List[int], s: str) -> List[int]:
        line = 1  
        sex = 0

        for i in s:
            w = widths[ord(i) - ord("a")]
            if sex + w > 100:
                line += 1
                sex = 0
            sex += w

        return [line, sex] 