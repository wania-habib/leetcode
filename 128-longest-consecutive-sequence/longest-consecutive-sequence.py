class Solution:
    def longestConsecutive(self, nums: list[int]) -> int:
        a = set(nums)
        best = 0

        for i in a:
            if( i-1) not in a:
                l = 1
                while (l+i) in a:
                    l +=1
                if l > best:
                    best = l
        return best
