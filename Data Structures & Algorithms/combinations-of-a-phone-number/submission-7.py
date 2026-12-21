class Solution:
    def letterCombinations(self, digits: str) -> List[str]:

        res = []
        mapa = {
            "2": "abc",
            "3": "def",
            "4": "ghi",
            "5": "jkl",
            "6": "mno",
            "7": "pqrs",
            "8": "tuv",
            "9": "wxyz"
        }

        if not digits:
            return []



        def backtracking(i,string):

            if i >= len(digits):
                res.append(string)
                return

            for slovo in mapa[digits[i]]:

                string += slovo
                backtracking(i+1,string)
                string = string[:-1]

        backtracking(0,"")
        return res

            
            

            


        