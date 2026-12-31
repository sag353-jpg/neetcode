class Solution:
    def getConcatenation(self, nums: List[int]) -> List[int]:
        copy = nums[::1]
        for num in nums:
            copy.append(num)
        return copy