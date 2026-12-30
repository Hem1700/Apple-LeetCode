"""
LC 143. Reorder List
Difficulty: Medium
Pattern: Mid + reverse + merge
LeetCode: https://leetcode.com/problems/reorder-list/

Reorder L0->L1->...->Ln-1->Ln into L0->Ln->L1->Ln-1->L2->Ln-2->...

Hint:
    Find middle; reverse second half; interleave.
"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _common import ListNode, build, to_list


def reorder_list(head: ListNode) -> None:
    # Your code here (modify in place)
    pass


if __name__ == "__main__":
    h = build([1, 2, 3, 4])
    reorder_list(h)
    print(to_list(h))  # expected [1, 4, 2, 3]
