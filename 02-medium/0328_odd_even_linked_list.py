"""
LC 328. Odd Even Linked List
Difficulty: Medium
Pattern: Pointer rewire
LeetCode: https://leetcode.com/problems/odd-even-linked-list/

Group all odd-indexed nodes then all even-indexed nodes; preserve relative order.

Hint:
    Two heads (odd, even); interleave pointers; stitch even list to tail of odd.
"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _common import ListNode, build, to_list


def odd_even_list(head: ListNode) -> ListNode:
    # Your code here
    pass


if __name__ == "__main__":
    print(to_list(odd_even_list(build([1, 2, 3, 4, 5]))))  # expected [1,3,5,2,4]
