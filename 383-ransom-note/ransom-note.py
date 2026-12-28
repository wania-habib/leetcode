class Solution:
    def canConstruct(self, ran: str, mag: str) -> bool:
        a = {}
        b = {}

        for i in ran:
            if i not in a:
                a[i] = 1
            else:
                a[i] +=1
        
        for j in mag:
            if j not in b:
                b[j] =1
            else:
                b[j] +=1

        for k in a:
            if k not in b or b[k] < a[k]:
                return False
            
        return True
            