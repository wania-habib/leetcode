class Solution:
    def maxProfit(self, pri: list[int]) -> int:
        min_p = pri[0]
        max_pro = 0

        for i in range(1, len(pri)):
            price = pri[i]
            diff = price - min_p
            max_pro = max(max_pro, diff)
     
            min_p = min(min_p, price)
        return max_pro
    

        
        

        

