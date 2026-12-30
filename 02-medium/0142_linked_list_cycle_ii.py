"""
LC 142. Linked List Cycle II
Difficulty: Medium
Pattern: Floyd's with cycle start
LeetCode: https://leetcode.com/problems/linked-list-cycle-ii/

If a linked list has a cycle, return the node where it begins. Else None.

Hint:
    Floyd's: slow/fast meet; then reset slow to head and advance both by 1; meet at cycle start.
"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _common import ListNode


def detect_cycle(head: ListNode) -> ListNode:
    # Your code here
    pass


if __name__ == "__main__":
    a, b, c, d = ListNode(3), ListNode(2), ListNode(0), ListNode(-4)
    a.next = b; b.next = c; c.next = d; d.next = b
    print(detect_cycle(a).val if detect_cycle(a) else None)  # expected 2
