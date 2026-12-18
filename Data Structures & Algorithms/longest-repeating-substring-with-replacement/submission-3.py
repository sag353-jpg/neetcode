class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        window = []
        freq = {}
        ans = 0
        for i in range(len(s)):
            window.append(s[i])
            if s[i] in freq:
                freq[s[i]] += 1
            else:
                freq[s[i]] = 1
            replacement = len(window) - max(freq.values())
            while replacement > k:
                freq[window[0]] -= 1
                window.pop(0)
                replacement = len(window) - max(freq.values())
            ans = max(ans, len(window))
        return ans

            
                
           