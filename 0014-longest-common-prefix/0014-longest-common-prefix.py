class Solution:
    def longestCommonPrefix(self, strs: list[str]) -> str:
        

        for i in range(len(strs[0])):
            for j in range(1, len(strs)):
                if i <= j and strs[0][i] != strs[j][i]:
                    return strs[0][:i]

        return strs[0]