class Solution:
    def maxArea(self, heights: List[int]) -> int:
        left = 0
        right = len(heights) - 1
        area = []
        for i in range(len(heights)):
            area.append(min(heights[right],heights[left]) * (right - left))
            if heights[right] > heights[left]:
                left += 1
            else: 
                right -= 1
        final = max(area)
        return final
        