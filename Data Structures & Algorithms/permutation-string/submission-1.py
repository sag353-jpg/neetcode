class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        k = len(s1)
        window = s2[0:k]
        for right in range(len(s2)):
            check = "".join(sorted(window))
            if check == "".join(sorted(s1)):
                return True
            else: 
                window = s2[0+right:k+right]
        return False 

        