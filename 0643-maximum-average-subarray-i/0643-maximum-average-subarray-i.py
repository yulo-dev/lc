class Solution:
    def findMaxAverage(self, nums: list[int], k: int) -> float:
        
        left = 0
        tot = sum(nums[:k])
        res = tot

        for right in range(k,len(nums)):
            tot += (nums[right] - nums[left])
            res = max(res, tot)
            left += 1

        return res / k
