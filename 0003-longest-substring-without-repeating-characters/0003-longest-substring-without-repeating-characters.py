class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        
        #no duplicate character: expand right
        #contain duplicate: expand left
        #use dictionary to maintain character and index
        #stop shrinking: when np udplicate character
        #output: max(res, right - left + 1)

        left = 0
        right = 0

        window = defaultdict(int) #character: count
        res = float("-inf")

        for right in range(len(s)):
            window[s[right]] += 1

            while window[s[right]] > 1:
                window[s[left]] -= 1
                if window[s[left]] == 0:
                    del window[s[left]]
                left += 1

            res = max(res, right - left + 1)

        return res if res != float("-inf") else 0