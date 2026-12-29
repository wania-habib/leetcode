class Solution:
    def groupAnagrams(self, strs: list[str]) -> list[list[str]]:
        a = {}

        for i in strs:
            b = "".join(sorted(i))

            if b not in a:
                a[b] = [i]
            else:
                a[b].append(i)

        return list(a.values())
        

            


        