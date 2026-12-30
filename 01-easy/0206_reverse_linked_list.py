"""
LC 206. Reverse Linked List
Difficulty: Easy
Pattern: Iterative pointer reversal
LeetCode: https://leetcode.com/problems/reverse-linked-list/

Reverse a singly linked list.

Hint:
    prev, curr; while curr: nxt = curr.next; curr.next = prev; prev = curr; curr = nxt. Return prev.
"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _common import ListNode, build, to_list


def reverse_list(head: ListNode) -> ListNode:
    # Your code here
    pass


if __name__ == "__main__":
    print(to_list(reverse_list(build([1, 2, 3, 4, 5]))))  # expected [5,4,3,2,1]
