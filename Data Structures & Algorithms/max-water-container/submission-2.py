class Solution:
    def maxArea(self, heights: List[int]) -> int:
        right, left = len(heights) - 1, 0
        def findArea():
            a = min(heights[right], heights[left]) * abs(right - left)
            return a

        area = 0
        largest = 0
        while right > left:
            area = findArea()
            if heights[right] < heights[left]:
                right -= 1
            else:
                left += 1
            largest = max(area, largest)
        return largest