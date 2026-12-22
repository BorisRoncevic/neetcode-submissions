class Solution:
    def maxSubArray(self, nums: List[int]) -> int:
        n = len(nums)
        res = nums[0]
        j = 0
        trenutni = 0

        for i in range(j,n):
            trenutni += nums[i]
            res = max(res,trenutni)
            if trenutni < 0 :
                trenutni = 0

        return res

    
        