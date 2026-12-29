class Solution:
    def majorityElement(self, nums: list[int]) -> int:
        a = {}

        for i in nums:
            if i not in a:
                a[i] =1
            else:
                a[i] +=1
        b = max(a, key = a.get)
        return b
        

        