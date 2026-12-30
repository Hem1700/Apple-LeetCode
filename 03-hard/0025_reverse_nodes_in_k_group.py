"""
LC 25. Reverse Nodes in k-Group
Difficulty: Hard
Pattern: Linked-list segment reversal
LeetCode: https://leetcode.com/problems/reverse-nodes-in-k-group/

Reverse nodes of a linked list in groups of k. Leftover at the end stays as-is.

Hint:
    Check that k nodes remain; reverse the next k; link tail of new segment to the recursive result.
"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _common import ListNode, build, to_list


def reverse_k_group(head: ListNode, k: int) -> ListNode:
    # Your code here
    pass


if __name__ == "__main__":
    print(to_list(reverse_k_group(build([1, 2, 3, 4, 5]), 2)))  # expected [2,1,4,3,5]
    print(to_list(reverse_k_group(build([1, 2, 3, 4, 5]), 3)))  # expected [3,2,1,4,5]
