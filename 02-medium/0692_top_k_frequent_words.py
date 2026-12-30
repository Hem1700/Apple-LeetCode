"""
LC 692. Top K Frequent Words
Difficulty: Medium
Pattern: Heap with custom compare
LeetCode: https://leetcode.com/problems/top-k-frequent-words/

Return the k most frequent words; ties broken lexicographically.

Hint:
    Counter + heapq with (-count, word) key.
"""
from typing import List


def top_k_frequent_words(words: List[str], k: int) -> List[str]:
    # Your code here
    pass


if __name__ == "__main__":
    print(top_k_frequent_words(["i", "love", "leetcode", "i", "love", "coding"], 2))  # ["i", "love"]
