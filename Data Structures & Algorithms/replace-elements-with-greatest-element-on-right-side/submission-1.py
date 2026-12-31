class Solution:
    def replaceElements(self, arr: List[int]) -> List[int]:
        final = [None]
        final[-1] = -1
        for i in range(len(arr) - 1, 0, -1):
            if arr[i] > final[-1]:
                final.append(arr[i])
            else:
                final.append(final[-1])
        final = final[::-1]
        return final