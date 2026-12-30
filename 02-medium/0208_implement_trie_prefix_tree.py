"""
LC 208. Implement Trie
Difficulty: Medium
Pattern: Trie
LeetCode: https://leetcode.com/problems/implement-trie-prefix-tree/

Implement insert / search / startsWith.

Hint:
    Dict-of-dicts per char with an is_end flag.
"""
class Trie:
    def __init__(self):
        pass

    def insert(self, word: str) -> None:
        pass

    def search(self, word: str) -> bool:
        pass

    def startsWith(self, prefix: str) -> bool:
        pass


if __name__ == "__main__":
    t = Trie()
    t.insert("apple")
    print(t.search("apple"))     # expected True
    print(t.search("app"))       # expected False
    print(t.startsWith("app"))   # expected True
