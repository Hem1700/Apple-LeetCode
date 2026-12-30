"""
LC 23. Merge k Sorted Lists
Difficulty: Hard
Pattern: Min-heap or divide and conquer
LeetCode: https://leetcode.com/problems/merge-k-sorted-lists/

Merge k sorted linked lists into one sorted list.

Hint:
    Push (val, idx, node) tuples into a min-heap; pop + advance. O(N log k).
"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from typing import List
from _common import ListNode, build, to_list


def merge_k_lists(lists: List[ListNode]) -> ListNode:
    # Your code here
    pass


if __name__ == "__main__":
    ls = [build([1, 4, 5]), build([1, 3, 4]), build([2, 6])]
    print(to_list(merge_k_lists(ls)))  # expected [1,1,2,3,4,4,5,6]
