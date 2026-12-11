class Solution:
    def evaluate(self, s: str, knowledge: list[list[str]]) -> str:
        res = []
        i = 0
        mapping = {}

        for key, val in knowledge:
            mapping[key] = val

        while i < len(s):
            if s[i] == "(":
                j = i + 1

                while j < len(s) and s[j] != ")":
                    j += 1

                key = s[i+1:j]
                res.append(mapping.get(key, "?"))
                i = j+1
            else:
                res.append(s[i])
                i += 1

        return "".join(res)
