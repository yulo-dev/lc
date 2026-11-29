class Solution:
    def canPartition(self, nums: list[int]) -> bool:
        
        if sum(nums) % 2 > 0:
            return False

        target = sum(nums) // 2
        dp = [False] * (target + 1)
        dp[0] = True

        for n in nums:
            for i in range(target, n - 1, -1):
                dp[i] = dp[i] or dp[i - n]

        return dp[target]