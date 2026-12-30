"""
LC 160. Intersection of Two Linked Lists
Difficulty: Easy
Pattern: Two pointers, swap heads
LeetCode: https://leetcode.com/problems/intersection-of-two-linked-lists/

Find the node where two singly linked lists intersect (by reference, not value).

Hint:
    Advance both pointers; when one reaches end, redirect to the other's head. They meet at the intersection or at None.
"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _common import ListNode


def get_intersection_node(a: ListNode, b: ListNode) -> ListNode:
    # Your code here
    pass


if __name__ == "__main__":
    shared = ListNode(8, ListNode(4, ListNode(5)))
    a = ListNode(4, ListNode(1, shared))
    b = ListNode(5, ListNode(6, ListNode(1, shared)))
    print(get_intersection_node(a, b).val)  # expected 8
