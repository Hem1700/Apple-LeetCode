"""
LC 19. Remove Nth Node From End of List
Difficulty: Medium
Pattern: Two pointers with gap
LeetCode: https://leetcode.com/problems/remove-nth-node-from-end-of-list/

Remove the nth node from the end of a linked list.

Hint:
    Advance fast by n, then move slow and fast together. slow lands just before the target.
"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _common import ListNode, build, to_list


def remove_nth_from_end(head: ListNode, n: int) -> ListNode:
    # Your code here
    pass


if __name__ == "__main__":
    print(to_list(remove_nth_from_end(build([1, 2, 3, 4, 5]), 2)))  # expected [1,2,3,5]
