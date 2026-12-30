"""
LC 2. Add Two Numbers
Difficulty: Medium
Pattern: Linked-list digit arithmetic
LeetCode: https://leetcode.com/problems/add-two-numbers/

Two linked lists represent non-negative integers in REVERSE order. Return the sum as a linked list.

Hint:
    Walk both, track carry. Dummy head simplifies the result.
"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _common import ListNode, build, to_list


def add_two_numbers(l1: ListNode, l2: ListNode) -> ListNode:
    # Your code here
    pass


if __name__ == "__main__":
    print(to_list(add_two_numbers(build([2, 4, 3]), build([5, 6, 4]))))  # expected [7,0,8]
