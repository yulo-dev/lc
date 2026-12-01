class Codec:
    def encode(self, strs: List[str]) -> str:
        """Encodes a list of strings to a single string.
        """
        encoded_string = ""

        for s in strs:
            prefix_n = str(len(s))
            encoded_string += prefix_n
            encoded_string += '#'
            encoded_string += s
            
        return encoded_string


    def decode(self, s: str) -> List[str]:
        """Decodes a single string to a list of strings.
        """
        
        strs = []
        i = 0
        idx = 0
        while i < len(s):
            if s[i] != "#":
                idx = idx * 10 + int(s[i])
                i += 1
            else:
                strs.append(s[i+1: i+1+idx])
                i += idx + 1
                idx = 0
            
        return strs


# Your Codec object will be instantiated and called as such:
# codec = Codec()
# codec.decode(codec.encode(strs))