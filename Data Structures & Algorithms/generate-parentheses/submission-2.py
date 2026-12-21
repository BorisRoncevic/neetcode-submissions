class Solution:
    def generateParenthesis(self, n: int) -> List[str]:

        res = []
        path = []

        def dfs(opened, closed):

            if opened == closed == n:
                #res.append(path.copy())
                res.append("".join(path))
                return

            if opened < n:
                path.append("(")
                dfs(opened+1,closed)
                path.pop()

            if closed<opened:
                path.append(")")
                dfs(opened,closed+1)
                path.pop()

        dfs(0,0)
        return res