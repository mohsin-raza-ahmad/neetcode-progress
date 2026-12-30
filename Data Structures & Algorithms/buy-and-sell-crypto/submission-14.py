class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        maxp = 0
        if len(prices) == 0 or len(prices) == 1:
            return 0
        l = 0
        r = 1
        while r < len(prices):
            if prices[l] < prices[r]:
                curp = prices[r] - prices[l]
                maxp = max(maxp, curp)
            else:
                l=r
            r+=1
        return maxp