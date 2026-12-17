class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        window = []
        seen = {}
        ans = 0
        right = 0
        for i in range(len(s)):
            if len(window) == 0:
                seen[s[i]] = 1
            window.append(s[i])
            right += 1
            if s[i] in seen and len(window) != 1:
                seen[s[i]] += 1
            else:
                seen[s[i]] = 1
            while seen[s[i]] >= 2:
                key = window.pop(0)
                seen[key] -= 1
                right -= 1
            ans = max(ans, len(window))
        return ans
        
        