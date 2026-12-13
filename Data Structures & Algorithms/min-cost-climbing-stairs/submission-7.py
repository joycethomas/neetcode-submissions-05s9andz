class Solution:
    def minCostClimbingStairs(self, cost: List[int]) -> int:
        s1 = cost[-1]
        s2 = cost[-2]
        i = len(cost) - 3

        while i >= 0:
            temp = cost[i] + min(s1, s2)
            s1, s2 = s2, temp
            i -= 1

        return min(s1, s2)