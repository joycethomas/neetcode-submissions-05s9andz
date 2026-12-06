class Solution:
    def climbStairs(self, n: int) -> int:
        s1 = 2
        s2 = 3

        if n == 1:
            return 1
        if n == 2:
            return s1
        if n == 3:
            return s2
        
        i = 3
        while i < n:
            s1, s2 = s2, s1 + s2
            i += 1
        
        return s2

        