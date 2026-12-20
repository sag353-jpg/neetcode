class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        length = len(s1)
        for i in range(len(s2)):
            window = s2[i:length+i:1]
            if "".join(sorted(window)) == "".join(sorted(s1)):
                return True
        return False 