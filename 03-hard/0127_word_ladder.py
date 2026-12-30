"""
LC 127. Word Ladder
Difficulty: Hard
Pattern: BFS
LeetCode: https://leetcode.com/problems/word-ladder/

Transform beginWord to endWord one letter at a time; each intermediate must be in wordList. Return shortest length.

Hint:
    BFS. Pre-index by wildcard patterns ('h*t', '*ot', ...) for O(1) neighbors.
"""
from typing import List


def ladder_length(begin_word: str, end_word: str, word_list: List[str]) -> int:
    # Your code here
    pass


if __name__ == "__main__":
    print(ladder_length("hit", "cog", ["hot","dot","dog","lot","log","cog"]))  # expected 5
