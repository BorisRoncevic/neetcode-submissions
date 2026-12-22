class Solution:
    def canCompleteCircuit(self, gas: List[int], cost: List[int]) -> int:

        if sum(gas) < sum(cost):
            return -1
        res = 0
        
        trenutni = 0

        for i in range(len(gas)):
            trenutni += (gas[i] - cost[i])
            if trenutni < 0:
                trenutni = 0
                res = i+1
        return res