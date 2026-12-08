class Solution:
    def minCostClimbingStairs(self, cost: List[int]) -> int:
        step1 = cost[-1]
        step2 = cost[-2]
        i = len(cost) - 3
        
        while i >= 0:
            temp = cost[i] + min(step1, step2)
            step1, step2 = step2, temp
            i -= 1

        return min(step1, step2)