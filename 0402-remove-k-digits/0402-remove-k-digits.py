class Solution:
    def removeKdigits(self, num: str, k: int) -> str:
        
        res = ""
        stack = []
        n = len(num)

        if k >= n:
            return "0"

        for i in range(n):
            while stack and k > 0 and stack[-1] > num[i]:
                stack.pop()
                k -= 1
            
            stack.append(num[i])

        while k > 0 and stack:
            stack.pop()
            k -= 1

        res = ''.join(stack).lstrip("0")

        return res if res else "0"