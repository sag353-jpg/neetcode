class Solution:

    def encode(self, strs: List[str]) -> str:
        encoded = ""
        for string in strs:
            encoded += str(len(string)) + "#" + string
        return encoded
    def decode(self, s: str) -> List[str]:
        i = 0
        final = []

        while i < len(s):
            j = i

            while j < len(s) and s[j] != "#":
                j += 1

            length = int(s[i:j])
            final.append(s[j+1:j+1+length:1])
            i = j + 1 + length
        return final




