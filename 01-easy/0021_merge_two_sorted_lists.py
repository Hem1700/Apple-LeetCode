"""
LC 21. Merge Two Sorted Lists
Difficulty: Easy
Pattern: Two pointers on linked lists
LeetCode: https://leetcode.com/problems/merge-two-sorted-lists/

Merge two sorted linked lists into one sorted list by splicing the nodes.

Hint:
    Use a dummy head; walk both lists, append the smaller head.
"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _common import ListNode, build, to_list


def merge_two_lists(a: ListNode, b: ListNode) -> ListNode:
    # Your code here
    pass


if __name__ == "__main__":
    print(to_list(merge_two_lists(build([1, 2, 4]), build([1, 3, 4]))))  # [1,1,2,3,4,4]
    print(to_list(merge_two_lists(build([]), build([0]))))                # [0]
