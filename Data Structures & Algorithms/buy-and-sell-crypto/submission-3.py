class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        # [10,1,5,6,7,1]
        # loop each item
        # sum each item in the rest of the array forward
        # check against a against the highest return up to that moment.
        # update if value is higher.
        # 0 as default if no profit or sum is < 0

        buy = prices[0]
        sell = 0

        highest = 0
        # [10,1,5,6,7,1]
        for price in prices:
            roi = price - buy
            if roi > highest:
                highest = roi
            if price < buy:
                buy = price
            print(buy, sell, highest)
            
            
            
        return highest
