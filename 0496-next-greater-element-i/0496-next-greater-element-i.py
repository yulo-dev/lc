class Solution:
    def nextGreaterElement(self, nums1: list[int], nums2: list[int]) -> list[int]:
        
        res = []
        
        from collections import defaultdict
        nums2_res = defaultdict(int)

        n = len(nums2)
        stack = []

        for i in range(n-1, -1, -1):
            while stack and stack[-1] <= nums2[i]:
                stack.pop()
            nums2_res[nums2[i]] = stack[-1] if stack else -1
            stack.append(nums2[i])

        for n in nums1:
            res.append(nums2_res[n])

        return res