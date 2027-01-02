class Solution:
    def longestConsecutive(self, nums: list[int]) -> int:
        a = set(nums) 
        seq = 0  

        for i in a:
            if (i-1) not in a:
                leng = 1
                while (i + leng) in a:
                    leng += 1
                if seq < leng:
                    seq = leng
        return seq

                








