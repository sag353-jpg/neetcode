class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        # Compute each left product
        lp = 1
        left = []
        for i in range(0, len(nums)):
            if i == 0:
                left.append(lp)
            else:
                lp = lp * nums[i-1]
                left.append(lp)
        
        # Compute each right product
        rp = 1
        right = []
        for i in range(len(nums) - 1, -1, -1):
            if i == len(nums) - 1:
                right.append(rp)
            else:
                rp = rp * nums[i+1]
                right.append(rp)
        
        # Reverse right products to be oriented correctly
        right = right[::-1]

        # Compute final values
        final = []
        for i in range(len(nums)):
            final.append(left[i] * right[i])
        return final


        