"""
LC 24. Swap Nodes in Pairs
Difficulty: Medium
Pattern: Linked list rewire
LeetCode: https://leetcode.com/problems/swap-nodes-in-pairs/

Swap every two adjacent nodes (not values — nodes).

Hint:
    Dummy head; three-pointer rewiring in a loop.
"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _common import ListNode, build, to_list


def swap_pairs(head: ListNode) -> ListNode:
    # Your code here
    pass


if __name__ == "__main__":
    print(to_list(swap_pairs(build([1, 2, 3, 4]))))  # expected [2,1,4,3]
