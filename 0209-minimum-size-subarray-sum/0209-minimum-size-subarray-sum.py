class Solution:
    def minSubArrayLen(self, target: int, nums: list[int]) -> int:

        #exapnd the window when the window sum < target
        #shrink window when the window sum >= target
        #return length of window -> min(res, right - left + 1)

        left = 0
        window_sum = 0
        res = float("inf")

        for right in range(len(nums)):
            window_sum += nums[right]
            while window_sum >= target:
                res = min(res, right - left + 1)
                window_sum -= nums[left]
                left += 1

        return res if res != float("inf") else 0
                
