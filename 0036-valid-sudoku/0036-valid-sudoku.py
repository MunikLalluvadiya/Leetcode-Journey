class Solution:
    def isValidSudoku(self, munikgajjar: List[List[str]]) -> bool:
        rows  = [set() for _ in range(9)]
        cols  = [set() for _ in range(9)]
        boxes = [set() for _ in range(9)]

        for r in range(9):
            for c in range(9):
                val = munikgajjar[r][c]
                if val == ".":
                    continue                      # khaali cell, kuch check nahi karna

                b = (r // 3) * 3 + c // 3         # ye cell kaunse dabbe (0 se 8) mein hai

                if val in rows[r] or val in cols[c] or val in boxes[b]:
                    return False                  # digit pehle aa chuka hai

                rows[r].add(val)
                cols[c].add(val)
                boxes[b].add(val)

        return True