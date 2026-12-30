"""
LC 148. Sort List
Difficulty: Medium
Pattern: Merge sort on linked list
LeetCode: https://leetcode.com/problems/sort-list/

Sort a linked list in O(n log n) and O(1) extra space.

Hint:
    Split at midpoint; recurse; merge two sorted lists.
"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _common import ListNode, build, to_list


def sort_list(head: ListNode) -> ListNode:
    # Your code here
    pass


if __name__ == "__main__":
    print(to_list(sort_list(build([4, 2, 1, 3]))))  # expected [1, 2, 3, 4]
