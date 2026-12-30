"""
LC 876. Middle of the Linked List
Difficulty: Easy
Pattern: Slow/fast pointers
LeetCode: https://leetcode.com/problems/middle-of-the-linked-list/

Return the middle node of a linked list. For even length, return the second middle.

Hint:
    slow by 1, fast by 2. When fast hits end, slow is at middle.
"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _common import ListNode, build, to_list


def middle_node(head: ListNode) -> ListNode:
    # Your code here
    pass


if __name__ == "__main__":
    print(to_list(middle_node(build([1, 2, 3, 4, 5]))))     # expected [3,4,5]
    print(to_list(middle_node(build([1, 2, 3, 4, 5, 6]))))  # expected [4,5,6]
