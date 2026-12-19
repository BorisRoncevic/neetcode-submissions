class Solution:
    def plusOne(self, digits: List[int]) -> List[int]:
        res = digits[::-1]
        carry = 1
        i = 0

        while carry:
            if i<len(res):
                if res[i] == 9:
                    res[i] = 0
                else:
                    res[i] +=1
                    carry = 0
            else:
                res.append(1)
                carry = 0
            i+=1

        return res[::-1]