"""
LC 472. Concatenated Words
Difficulty: Hard
Pattern: Trie + DFS, or word-break DP
LeetCode: https://leetcode.com/problems/concatenated-words/

Return words that are concatenations of 2+ other words in the list.

Hint:
    Build a set; per word run word-break DP; exclude the word itself.
"""
from typing import List


def find_all_concatenated_words(words: List[str]) -> List[str]:
    # Your code here
    pass


if __name__ == "__main__":
    print(find_all_concatenated_words(["cat", "cats", "dog", "catsdog"]))  # ["catsdog"]
