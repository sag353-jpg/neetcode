class Solution:
    def replaceElements(self, arr: List[int]) -> List[int]:
        final = [-1]
        for i in range(-1, -len(arr), -1):
            if final[i] < arr[i]:
                final.insert(0, arr[i])
            else:
                final.insert(0, final[i])
        return final