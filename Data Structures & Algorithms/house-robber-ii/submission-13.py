class Solution:
    def rob(self, nums: List[int]) -> int:
        if not nums:
                return 0
        if len(nums) == 1:
            return nums[0]
        if len(nums) == 2:
            return max(nums[0], nums[1])




        def houserob(num):
            if not nums:
                return 0
            if len(nums) == 1:
                return nums[0]
            
            dp = [0] * len(num)
            dp[-1] = num[-1]
            dp[-2] = max(num[-1], num[-2])
            i = len(num) - 3

            while i >= 0:
                dp[i] = max(dp[i + 1], num[i] + dp[i + 2])
                i -= 1
            
            return dp[0]
        
        return max(houserob(nums[:-1]), houserob(nums[1:]))
