class Solution:
    def isPathCrossing(self, path: str) -> bool:
        temp = {"x":0, "y":0}
        seen = []

        for i in path:
            if i == "N":
                temp["y"] += 1 
                t = []
                for v in temp.values():
                    t.append(v)
                seen.append(t)
            elif i == "S":
                temp["y"] -= 1
                t = []
                for v in temp.values():
                    t.append(v)
                seen.append(t)
            elif i == "W":
                temp["x"] += 1
                t = []
                for v in temp.values():
                    t.append(v)
                seen.append(t)
            elif i == "E":
                temp["x"] -= 1
                t = []
                for v in temp.values():
                    t.append(v)
                seen.append(t)


        if [0,0] in seen or len(seen) != len(set(map(tuple, seen))):
            return True
        else:
            return False