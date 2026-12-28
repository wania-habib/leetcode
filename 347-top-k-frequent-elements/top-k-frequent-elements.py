class Solution:
    def topKFrequent(self, nums: list[int], k: int) -> list[int]:
        a = {}

        for i in nums:
            if i not in a:
                a[i] = 1
            else:
                a[i] +=1 

        top = sorted(a, key = a.get, reverse = True)[:k]

        return top