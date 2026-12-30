"""
LC 138. Copy List with Random Pointer
Difficulty: Medium
Pattern: Hashmap or weave-unweave
LeetCode: https://leetcode.com/problems/copy-list-with-random-pointer/

Deep copy a linked list where each node has random pointer.

Hint:
    Hashmap old -> new in one pass; wire next/random in second pass. OR interleave clones and unweave.
"""
# LC provides a Node with next and random fields.
class Node:
    def __init__(self, x: int, next=None, random=None):
        self.val = x
        self.next = next
        self.random = random


def copy_random_list(head: Node) -> Node:
    # Your code here
    pass


if __name__ == "__main__":
    print("Hint: ensure cloned next AND random point to clones, not originals.")
