class Solution:
    def judgeCircle(self, moves: str) -> bool:
        r = []
        for i in moves:
            if i == "D" and "U" in r :
                idx = r.index("U")   # index of the first x
                del r[idx]       # or: lst.pop(idx)
                continue
            
            if i == "U" and "D" in r :
                idx = r.index("D")   # index of the first x
                del r[idx]       # or: lst.pop(idx)
                continue

            if i == "R" and "L" in r :
                idx = r.index("L")   # index of the first x
                del r[idx]       # or: lst.pop(idx)
                continue
                
            if i == "L" and "R" in r :
                idx = r.index("R")   # index of the first x
                del r[idx]       # or: lst.pop(idx)
                continue

            r.append(i)
        return (True if len(r) == 0 else False)