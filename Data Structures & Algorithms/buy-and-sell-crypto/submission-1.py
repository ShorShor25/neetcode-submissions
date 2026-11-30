class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        max_profit = 0
        left = 0
        right = left + 1

        while right < len(prices):
            if prices[left] > prices[right]:
                left = right
                right = left + 1
            else:
                max_profit = max(prices[right]-prices[left], max_profit)
                right += 1
        return max_profit
        