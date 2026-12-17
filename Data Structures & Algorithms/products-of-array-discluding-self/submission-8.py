class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        right = []
        rp = 1
        for i in range(len(nums) - 1, -1, -1):
            if i == len(nums) - 1:
                right.append(rp)
            else:
                rp = rp * nums[i+1]
                right.append(rp)
        left = []
        lp = 1
        for i in range(0, len(nums), 1):
            if i == 0:
                left.append(lp)
            else:
                lp = lp * nums[i-1]
                left.append(lp)
        right = right[::-1]
        final = []
        for i in range(len(right)):
            final.append(left[i] * right[i])
        return final

        
            
        