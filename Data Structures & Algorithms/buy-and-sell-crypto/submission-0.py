class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        minimum = float('inf')
        result = 0
        for price in prices:
            if price < minimum:
                minimum = price

            if price - minimum > result:
                result = price - minimum
        return result
