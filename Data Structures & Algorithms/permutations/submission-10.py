class Solution:
    def permute(self, nums: List[int]) -> List[List[int]]:

        res = []
        path = []


        def dfs():

            if len(path) == len(nums):
                res.append(path.copy())
                return


            for n in nums:
                if n not in path:
                    path.append(n)
                    dfs()
                    path.pop()
        dfs()

        return res