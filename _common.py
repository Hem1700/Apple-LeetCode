"""Shared helpers for linked list and tree problems."""
from typing import List, Optional


class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next


class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


def build(vals):
    """Build a linked list from a Python list."""
    dummy = ListNode()
    cur = dummy
    for v in vals:
        cur.next = ListNode(v)
        cur = cur.next
    return dummy.next


def to_list(head):
    """Convert a linked list back to a Python list."""
    out = []
    while head:
        out.append(head.val)
        head = head.next
    return out


def build_tree(vals):
    """Build a binary tree from LeetCode-style level-order list (None for gaps)."""
    if not vals:
        return None
    it = iter(vals)
    root = TreeNode(next(it))
    queue = [root]
    for node in queue:
        try:
            v = next(it)
            if v is not None:
                node.left = TreeNode(v)
                queue.append(node.left)
        except StopIteration:
            break
        try:
            v = next(it)
            if v is not None:
                node.right = TreeNode(v)
                queue.append(node.right)
        except StopIteration:
            break
    return root
