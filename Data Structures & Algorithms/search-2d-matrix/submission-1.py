class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        top, bottom = 0, len(matrix) - 1
        while bottom >= top:
            mid_row = (top + bottom) // 2
            if target > matrix[mid_row][-1]:
                top = mid_row + 1
            elif target < matrix[mid_row][0]:
                bottom = mid_row - 1
            else:
                break
        left, right = 0, len(matrix[0]) - 1
        while right >= left:
            mid_col = (left + right) // 2
            if target > matrix[mid_row][mid_col]:
                left = mid_col + 1
            elif target < matrix[mid_row][mid_col]:
                right = mid_col - 1
            else:
                return True
        return False