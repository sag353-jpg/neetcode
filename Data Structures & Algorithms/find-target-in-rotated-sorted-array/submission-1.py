class Solution:
    def search(self, nums: List[int], target: int) -> int:
        def find_rotations():
            l, r = 0, len(nums)-1 
            while l < r:
                mid = (l + r) // 2
                if nums[mid] > nums[r]:
                    l = mid + 1
                else:
                    r = mid
            if l != 0:
                return l
            else:
                return len(nums)

        rotations = find_rotations()
        l, r = 0, len(nums) - 1
        while l <= r:
            mid = (l + r) // 2
            index = (mid + rotations) % len(nums)
            if nums[index] == target:
                return index
            elif target > nums[index]:
                l = mid + 1
            else:
                r = mid - 1 
        return -1

            
