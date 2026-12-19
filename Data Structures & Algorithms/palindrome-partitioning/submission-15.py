class Solution:
    def partition(self, s: str) -> List[List[str]]:
        res = []
        path = []
        n = len(s)

        def IsPalindrome(substring):
            l = 0
            r = len(substring) - 1

            if len(substring) == 1:
                return True
            while l<r:
                if substring[l] != substring[r]:
                    return False
                l+=1
                r-=1
            return True

            
        def dfs(pos):
            if pos == n :
                res.append(path.copy())
                return
                
            for i in range(pos,n):

                substring = s[pos:i+1]
                if IsPalindrome(substring):
                    path.append(substring)
                    dfs(i+1)
                    path.pop()
       

        dfs(0)
        return res