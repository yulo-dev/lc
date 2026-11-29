class TrieNode:
    def __init__(self):
        self.children = {} #word -> child TrieNode
        self.is_end = False

        # map each character to its child TrieNode
        # "word"
        #root -- "w" -> TrieNode
        #                \__ "o" -> TrieNode
        #                            \__ "r" -> TrieNode
        #                                          \__"d" -> TrieNode (end)

        #root.children = {"w": node_w}
        #node_w.children = {"o": node_o}
        #node_o.children = {"r": node_r}
        #node_r.children = {"d": node_d}
        #node_d.children = {}

class Trie:

    def __init__(self):
        self.root = TrieNode()
        
    def insert(self, word: str) -> None:
        curr = self.root

        for w in word:
            if w not in curr.children:
                curr.children[w] = TrieNode()

            curr = curr.children[w]
            
        curr.is_end = True

    def search(self, word: str) -> bool:
        curr = self.root

        for w in word:
            if w not in curr.children:
                return False

            curr = curr.children[w]
            
        return curr.is_end
        

    def startsWith(self, prefix: str) -> bool:
        curr = self.root

        for w in prefix:
            if w not in curr.children:
                return False

            curr = curr.children[w]
            
        return True


# Your Trie object will be instantiated and called as such:
# obj = Trie()
# obj.insert(word)
# param_2 = obj.search(word)
# param_3 = obj.startsWith(prefix)