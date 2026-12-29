class Solution:
    def getConcatenation(self, nums: List[int]) -> List[int]:
        ans = nums[::1]
        for num in nums:
            ans.append(num)
        return ans