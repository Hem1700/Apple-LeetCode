"""
LC 212. Word Search II
Difficulty: Hard
Pattern: Trie + DFS
LeetCode: https://leetcode.com/problems/word-search-ii/

Return every word from the dictionary that appears in the board.

Hint:
    Build a trie of the words; DFS the board, walking the trie.
"""
from typing import List


def find_words(board: List[List[str]], words: List[str]) -> List[str]:
    # Your code here
    pass


if __name__ == "__main__":
    b = [["o","a","a","n"],["e","t","a","e"],["i","h","k","r"],["i","f","l","v"]]
    print(find_words(b, ["oath","pea","eat","rain"]))  # expected ["oath","eat"]
