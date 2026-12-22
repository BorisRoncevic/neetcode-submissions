class Solution:
    def maxSubArray(self, nums: List[int]) -> int:
        res = nums[0]
        trenutni = 0
        j = 0

        for i in range(len(nums)):
            trenutni += nums[i]
            res = max(res, trenutni)

            if trenutni < 0:
                trenutni = 0
                j = i + 1

        return res