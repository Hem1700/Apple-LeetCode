"""
LC 92. Reverse Linked List II
Difficulty: Medium
Pattern: Segment reversal
LeetCode: https://leetcode.com/problems/reverse-linked-list-ii/

Reverse nodes of a linked list from position left to right.

Hint:
    Dummy head; walk to node at left-1; reverse exactly (right-left) times by splicing the next node to the front of the segment.
"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _common import ListNode, build, to_list


def reverse_between(head: ListNode, left: int, right: int) -> ListNode:
    # Your code here
    pass


if __name__ == "__main__":
    print(to_list(reverse_between(build([1, 2, 3, 4, 5]), 2, 4)))  # expected [1,4,3,2,5]
