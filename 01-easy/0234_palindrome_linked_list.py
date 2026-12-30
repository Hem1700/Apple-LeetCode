"""
LC 234. Palindrome Linked List
Difficulty: Easy
Pattern: Find middle + reverse second half
LeetCode: https://leetcode.com/problems/palindrome-linked-list/

Return True if a singly linked list is a palindrome. O(1) extra space.

Hint:
    Find middle with slow/fast; reverse the second half; compare halves.
"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _common import ListNode, build


def is_palindrome_list(head: ListNode) -> bool:
    # Your code here
    pass


if __name__ == "__main__":
    print(is_palindrome_list(build([1, 2, 2, 1])))  # expected True
    print(is_palindrome_list(build([1, 2])))        # expected False
