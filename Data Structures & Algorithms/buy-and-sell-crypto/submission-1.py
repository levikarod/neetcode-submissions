class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        # [10,1,5,6,7,1]
        # loop each item
        # sum each item in the rest of the array forward
        # check against a against the highest return up to that moment.
        # update if value is higher.
        # 0 as default if no profit or sum is < 0

        highest = 0
        # [10,1,5,6,7,1]
        for bi in range(len(prices)-1):
            for si in range(bi, len(prices), 1):
                roi = prices[si] - prices[bi]
                if roi > highest:
                    highest = roi
              
        return highest

        