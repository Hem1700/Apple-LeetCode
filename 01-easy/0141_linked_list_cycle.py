"""
LC 141. Linked List Cycle
Difficulty: Easy
Pattern: Floyd's tortoise and hare
LeetCode: https://leetcode.com/problems/linked-list-cycle/

Return True if the linked list contains a cycle.

Hint:
    Two pointers, slow moves 1 and fast moves 2 per step. If they meet, there's a cycle.
"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _common import ListNode


def has_cycle(head: ListNode) -> bool:
    # Your code here
    pass


if __name__ == "__main__":
    # [3,2,0,-4] with tail connecting to index 1
    a, b, c, d = ListNode(3), ListNode(2), ListNode(0), ListNode(-4)
    a.next = b; b.next = c; c.next = d; d.next = b
    print(has_cycle(a))  # expected True
