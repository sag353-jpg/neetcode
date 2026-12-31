class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        freq_s = {}
        for char in s:
            if char in freq_s:
                freq_s[char] += 1
            else:
                freq_s[char] = 1
        freq_t = {}
        for char in t:
            if char in freq_t:
                freq_t[char] += 1
            else:
                freq_t[char] = 1
        if freq_s != freq_t:
            return False
        else:
            return True