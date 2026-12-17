class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        left = 0
        ans = 0
        window = []

        for right in range(len(prices)):
            window.append(prices[right])

            while right > left and prices[left] >= prices[right]:
                window.pop(0)
                left += 1

            if prices[right] > prices[left]:
                ans = max(ans, prices[right] - prices[left])

        return ans

                