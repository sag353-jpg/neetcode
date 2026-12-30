class Solution:
    def intersection(self, nums1: List[int], nums2: List[int]) -> List[int]:
        hash = {}
        final = []
        for num in nums1:
            if num not in hash:
                hash[num] = 1
            if num in hash:
                continue
        for num in nums2:
            if num in final:
                continue
            if num in hash:
                final.append(num)
        return final
        