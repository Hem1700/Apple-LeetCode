"""
LC 61. Rotate List
Difficulty: Medium
Pattern: Find-tail + rewire
LeetCode: https://leetcode.com/problems/rotate-list/

Rotate a linked list right by k places.

Hint:
    Measure length; k %= len; find new tail at length - k - 1; rewire.
"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _common import ListNode, build, to_list


def rotate_right(head: ListNode, k: int) -> ListNode:
    # Your code here
    pass


if __name__ == "__main__":
    print(to_list(rotate_right(build([1, 2, 3, 4, 5]), 2)))  # expected [4,5,1,2,3]
