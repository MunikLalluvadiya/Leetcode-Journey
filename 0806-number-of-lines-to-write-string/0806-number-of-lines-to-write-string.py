class Solution:
    def numberOfLines(self, widths: List[int], s: str) -> List[int]:
        line = 1  
        count = 0

        for i in s:
            w = widths[ord(i) - ord("a")]
            if count + w > 100:
                line += 1
                count = 0
            count += w

        return [line, count] 