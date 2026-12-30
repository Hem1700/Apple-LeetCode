"""
LC 269. Alien Dictionary
Difficulty: Hard
Pattern: Topological sort on char graph
LeetCode: https://leetcode.com/problems/alien-dictionary/

Given sorted words from an alien language, return a valid char order.

Hint:
    Edges from adjacent word differences; Kahn's topological sort over chars.
"""
from typing import List


def alien_order(words: List[str]) -> str:
    # Your code here
    pass


if __name__ == "__main__":
    print(alien_order(["wrt", "wrf", "er", "ett", "rftt"]))  # a valid order: "wertf"
