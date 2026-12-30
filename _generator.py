#!/usr/bin/env python3
"""Generate the Apple-LeetCode practice folder on the SanDisk."""
from pathlib import Path
import os

ROOT = Path("/Volumes/SANDISK SSD/Apple-LeetCode")

# Each entry: (num, slug, title, difficulty, pattern, description, hint, signature_and_example)
# signature_and_example is a multi-line string containing imports (if any), the def stub,
# and the __main__ test block.
PROBLEMS = [
    # ========================= EASY =========================
    (1, "two-sum", "Two Sum", "Easy", "Hashmap one-pass",
     "Given an array of integers nums and an integer target, return indices of the two numbers that add up to target. Exactly one solution; no reusing the same index.",
     "Store each value -> index as you scan. For each nums[i], look up (target - nums[i]).",
     """from typing import List


def two_sum(nums: List[int], target: int) -> List[int]:
    # Your code here
    pass


if __name__ == "__main__":
    print(two_sum([2, 7, 11, 15], 9))  # expected [0, 1]
    print(two_sum([3, 2, 4], 6))       # expected [1, 2]
"""),

    (20, "valid-parentheses", "Valid Parentheses", "Easy", "Stack",
     "Given a string of '()[]{}' characters, determine if the brackets are balanced and properly nested.",
     "Push openers onto a stack; on a closer, check that the stack top is its matching opener.",
     """def is_valid(s: str) -> bool:
    # Your code here
    pass


if __name__ == "__main__":
    print(is_valid("()[]{}"))  # expected True
    print(is_valid("(]"))      # expected False
    print(is_valid("([)]"))    # expected False
"""),

    (21, "merge-two-sorted-lists", "Merge Two Sorted Lists", "Easy", "Two pointers on linked lists",
     "Merge two sorted linked lists into one sorted list by splicing the nodes.",
     "Use a dummy head; walk both lists, append the smaller head.",
     """from _common import ListNode, build, to_list


def merge_two_lists(a: ListNode, b: ListNode) -> ListNode:
    # Your code here
    pass


if __name__ == "__main__":
    print(to_list(merge_two_lists(build([1, 2, 4]), build([1, 3, 4]))))  # [1,1,2,3,4,4]
    print(to_list(merge_two_lists(build([]), build([0]))))                # [0]
"""),

    (26, "remove-duplicates-from-sorted-array", "Remove Duplicates from Sorted Array", "Easy", "Read/write two pointers",
     "In-place, remove duplicates from a sorted array. Return new length k.",
     "writer walks forward only when nums[reader] != nums[writer-1].",
     """from typing import List


def remove_duplicates(nums: List[int]) -> int:
    # Your code here (modify nums in place)
    pass


if __name__ == "__main__":
    a = [1, 1, 2]
    k = remove_duplicates(a)
    print(k, a[:k])  # expected 2 [1, 2]
"""),

    (70, "climbing-stairs", "Climbing Stairs", "Easy", "DP / Fibonacci",
     "You can climb 1 or 2 steps at a time. How many distinct ways to reach step n?",
     "f(n) = f(n-1) + f(n-2). Rolling pair of ints is enough.",
     """def climb_stairs(n: int) -> int:
    # Your code here
    pass


if __name__ == "__main__":
    print(climb_stairs(2))  # expected 2
    print(climb_stairs(3))  # expected 3
    print(climb_stairs(5))  # expected 8
"""),

    (88, "merge-sorted-array", "Merge Sorted Array", "Easy", "Two pointers, fill from back",
     "Merge nums2 into nums1 (which has size m+n with trailing zeros) in place.",
     "Fill from the back so you never overwrite unread nums1 values.",
     """from typing import List


def merge(nums1: List[int], m: int, nums2: List[int], n: int) -> None:
    # Your code here (modify nums1 in place)
    pass


if __name__ == "__main__":
    a = [1, 2, 3, 0, 0, 0]
    merge(a, 3, [2, 5, 6], 3)
    print(a)  # expected [1, 2, 2, 3, 5, 6]
"""),

    (94, "binary-tree-inorder-traversal", "Binary Tree Inorder Traversal", "Easy", "Recursion / stack",
     "Return the inorder (left, root, right) traversal of a binary tree.",
     "Recursive is trivial; iterative uses a stack and walks left as far as possible before popping.",
     """from typing import List
from _common import TreeNode, build_tree


def inorder_traversal(root: TreeNode) -> List[int]:
    # Your code here
    pass


if __name__ == "__main__":
    print(inorder_traversal(build_tree([1, None, 2, 3])))  # expected [1, 3, 2]
"""),

    (101, "symmetric-tree", "Symmetric Tree", "Easy", "Mirror recursion",
     "Determine if a binary tree is a mirror of itself (left and right subtrees reflect).",
     "Recurse with (left, right); check left.val == right.val and (left.left mirrors right.right) and (left.right mirrors right.left).",
     """from _common import TreeNode, build_tree


def is_symmetric(root: TreeNode) -> bool:
    # Your code here
    pass


if __name__ == "__main__":
    print(is_symmetric(build_tree([1, 2, 2, 3, 4, 4, 3])))  # expected True
    print(is_symmetric(build_tree([1, 2, 2, None, 3, None, 3])))  # expected False
"""),

    (104, "maximum-depth-of-binary-tree", "Maximum Depth of Binary Tree", "Easy", "DFS recursion",
     "Return the height (longest root-to-leaf path) of a binary tree.",
     "max(depth(left), depth(right)) + 1.",
     """from _common import TreeNode, build_tree


def max_depth(root: TreeNode) -> int:
    # Your code here
    pass


if __name__ == "__main__":
    print(max_depth(build_tree([3, 9, 20, None, None, 15, 7])))  # expected 3
"""),

    (108, "convert-sorted-array-to-binary-search-tree", "Convert Sorted Array to BST", "Easy", "Divide and conquer",
     "Convert a sorted array into a height-balanced BST.",
     "Pick the middle as root; recurse on left and right halves.",
     """from typing import List
from _common import TreeNode


def sorted_array_to_bst(nums: List[int]) -> TreeNode:
    # Your code here
    pass


if __name__ == "__main__":
    t = sorted_array_to_bst([-10, -3, 0, 5, 9])
    print(t.val if t else None)  # expected 0 (or another valid middle)
"""),

    (110, "balanced-binary-tree", "Balanced Binary Tree", "Easy", "Post-order DFS",
     "Return True if the tree is height-balanced (every node's subtrees differ by at most 1).",
     "Return height from each node; propagate -1 (unbalanced) up the recursion.",
     """from _common import TreeNode, build_tree


def is_balanced(root: TreeNode) -> bool:
    # Your code here
    pass


if __name__ == "__main__":
    print(is_balanced(build_tree([3, 9, 20, None, None, 15, 7])))  # expected True
    print(is_balanced(build_tree([1, 2, 2, 3, 3, None, None, 4, 4])))  # expected False
"""),

    (121, "best-time-to-buy-and-sell-stock", "Best Time to Buy and Sell Stock", "Easy", "One-pass min tracking",
     "Given daily prices, find the maximum profit from a single buy+sell. Must sell after buying.",
     "Track the minimum price seen so far; profit = price - min_so_far.",
     """from typing import List


def max_profit(prices: List[int]) -> int:
    # Your code here
    pass


if __name__ == "__main__":
    print(max_profit([7, 1, 5, 3, 6, 4]))  # expected 5
    print(max_profit([7, 6, 4, 3, 1]))     # expected 0
"""),

    (125, "valid-palindrome", "Valid Palindrome", "Easy", "Two pointers + alnum skip",
     "Ignoring non-alphanumerics and case, is the string a palindrome?",
     "Opposite-end pointers; inner-while to skip non-alnum; compare lowercased characters.",
     """def is_palindrome(s: str) -> bool:
    # Your code here
    pass


if __name__ == "__main__":
    print(is_palindrome("A man, a plan, a canal: Panama"))  # expected True
    print(is_palindrome("race a car"))                      # expected False
"""),

    (136, "single-number", "Single Number", "Easy", "XOR cancellation",
     "Every element appears twice except one. Return the one.",
     "XOR all elements. a ^ a = 0, 0 ^ x = x, so pairs cancel and the loner remains.",
     """from typing import List


def single_number(nums: List[int]) -> int:
    # Your code here
    pass


if __name__ == "__main__":
    print(single_number([2, 2, 1]))        # expected 1
    print(single_number([4, 1, 2, 1, 2]))  # expected 4
"""),

    (141, "linked-list-cycle", "Linked List Cycle", "Easy", "Floyd's tortoise and hare",
     "Return True if the linked list contains a cycle.",
     "Two pointers, slow moves 1 and fast moves 2 per step. If they meet, there's a cycle.",
     """from _common import ListNode


def has_cycle(head: ListNode) -> bool:
    # Your code here
    pass


if __name__ == "__main__":
    # [3,2,0,-4] with tail connecting to index 1
    a, b, c, d = ListNode(3), ListNode(2), ListNode(0), ListNode(-4)
    a.next = b; b.next = c; c.next = d; d.next = b
    print(has_cycle(a))  # expected True
"""),

    (155, "min-stack", "Min Stack", "Easy", "Stack with running min",
     "Design a stack supporting push, pop, top, and get_min — all in O(1).",
     "Store pairs (val, current_min) on the stack, OR use a second stack of mins that only grows on new minima.",
     """class MinStack:
    def __init__(self):
        pass

    def push(self, val: int) -> None:
        pass

    def pop(self) -> None:
        pass

    def top(self) -> int:
        pass

    def get_min(self) -> int:
        pass


if __name__ == "__main__":
    s = MinStack()
    s.push(-2); s.push(0); s.push(-3)
    print(s.get_min())  # expected -3
    s.pop()
    print(s.top())       # expected 0
    print(s.get_min())   # expected -2
"""),

    (160, "intersection-of-two-linked-lists", "Intersection of Two Linked Lists", "Easy", "Two pointers, swap heads",
     "Find the node where two singly linked lists intersect (by reference, not value).",
     "Advance both pointers; when one reaches end, redirect to the other's head. They meet at the intersection or at None.",
     """from _common import ListNode


def get_intersection_node(a: ListNode, b: ListNode) -> ListNode:
    # Your code here
    pass


if __name__ == "__main__":
    shared = ListNode(8, ListNode(4, ListNode(5)))
    a = ListNode(4, ListNode(1, shared))
    b = ListNode(5, ListNode(6, ListNode(1, shared)))
    print(get_intersection_node(a, b).val)  # expected 8
"""),

    (169, "majority-element", "Majority Element", "Easy", "Boyer-Moore voting",
     "The majority element appears more than n/2 times. Return it.",
     "Boyer-Moore: keep a candidate and a count; count++ on match, count-- otherwise, reset when count hits 0.",
     """from typing import List


def majority_element(nums: List[int]) -> int:
    # Your code here
    pass


if __name__ == "__main__":
    print(majority_element([3, 2, 3]))                 # expected 3
    print(majority_element([2, 2, 1, 1, 1, 2, 2]))     # expected 2
"""),

    (191, "number-of-1-bits", "Number of 1 Bits", "Easy", "Bit manipulation",
     "Count the number of set bits (popcount) in an unsigned 32-bit int.",
     "n &= (n - 1) clears the lowest set bit; loop and count.",
     """def hamming_weight(n: int) -> int:
    # Your code here
    pass


if __name__ == "__main__":
    print(hamming_weight(11))          # expected 3  (1011)
    print(hamming_weight(2147483645))  # expected 30
"""),

    (198, "house-robber", "House Robber", "Easy", "DP",
     "Rob houses in a row; can't rob two adjacent. Maximize total.",
     "dp[i] = max(dp[i-1], dp[i-2] + nums[i]). Roll two variables.",
     """from typing import List


def rob(nums: List[int]) -> int:
    # Your code here
    pass


if __name__ == "__main__":
    print(rob([1, 2, 3, 1]))     # expected 4
    print(rob([2, 7, 9, 3, 1]))  # expected 12
"""),

    (202, "happy-number", "Happy Number", "Easy", "Cycle detection on int sequence",
     "Replace n with the sum of squared digits repeatedly. Return True if it reaches 1.",
     "Floyd cycle detection OR a seen-set. If we ever revisit, it's a cycle and not happy.",
     """def is_happy(n: int) -> bool:
    # Your code here
    pass


if __name__ == "__main__":
    print(is_happy(19))  # expected True
    print(is_happy(2))   # expected False
"""),

    (206, "reverse-linked-list", "Reverse Linked List", "Easy", "Iterative pointer reversal",
     "Reverse a singly linked list.",
     "prev, curr; while curr: nxt = curr.next; curr.next = prev; prev = curr; curr = nxt. Return prev.",
     """from _common import ListNode, build, to_list


def reverse_list(head: ListNode) -> ListNode:
    # Your code here
    pass


if __name__ == "__main__":
    print(to_list(reverse_list(build([1, 2, 3, 4, 5]))))  # expected [5,4,3,2,1]
"""),

    (217, "contains-duplicate", "Contains Duplicate", "Easy", "Hashset",
     "Return True if any value appears at least twice.",
     "len(set(nums)) != len(nums). Or scan with a seen set.",
     """from typing import List


def contains_duplicate(nums: List[int]) -> bool:
    # Your code here
    pass


if __name__ == "__main__":
    print(contains_duplicate([1, 2, 3, 1]))  # expected True
    print(contains_duplicate([1, 2, 3, 4]))  # expected False
"""),

    (226, "invert-binary-tree", "Invert Binary Tree", "Easy", "Recursion",
     "Invert a binary tree (swap left and right at every node).",
     "Recurse, swap children. One liner.",
     """from _common import TreeNode, build_tree


def invert_tree(root: TreeNode) -> TreeNode:
    # Your code here
    pass


if __name__ == "__main__":
    t = invert_tree(build_tree([4, 2, 7, 1, 3, 6, 9]))
    print(t.val, t.left.val, t.right.val)  # expected 4 7 2
"""),

    (234, "palindrome-linked-list", "Palindrome Linked List", "Easy", "Find middle + reverse second half",
     "Return True if a singly linked list is a palindrome. O(1) extra space.",
     "Find middle with slow/fast; reverse the second half; compare halves.",
     """from _common import ListNode, build


def is_palindrome_list(head: ListNode) -> bool:
    # Your code here
    pass


if __name__ == "__main__":
    print(is_palindrome_list(build([1, 2, 2, 1])))  # expected True
    print(is_palindrome_list(build([1, 2])))        # expected False
"""),

    (242, "valid-anagram", "Valid Anagram", "Easy", "Counter",
     "Return True if t is an anagram of s.",
     "Compare Counter(s) == Counter(t). Or sort both.",
     """def is_anagram(s: str, t: str) -> bool:
    # Your code here
    pass


if __name__ == "__main__":
    print(is_anagram("anagram", "nagaram"))  # expected True
    print(is_anagram("rat", "car"))          # expected False
"""),

    (268, "missing-number", "Missing Number", "Easy", "Sum formula / XOR",
     "nums has n distinct numbers in [0, n]. Return the missing one.",
     "Return n*(n+1)//2 - sum(nums). Or XOR trick.",
     """from typing import List


def missing_number(nums: List[int]) -> int:
    # Your code here
    pass


if __name__ == "__main__":
    print(missing_number([3, 0, 1]))                 # expected 2
    print(missing_number([9, 6, 4, 2, 3, 5, 7, 0, 1]))  # expected 8
"""),

    (283, "move-zeroes", "Move Zeroes", "Easy", "Read/write two pointers",
     "Move all zeroes to the end, preserving the relative order of non-zeros. In place.",
     "writer only advances on non-zero; swap(nums[writer], nums[reader]).",
     """from typing import List


def move_zeroes(nums: List[int]) -> None:
    # Your code here (modify in place)
    pass


if __name__ == "__main__":
    a = [0, 1, 0, 3, 12]
    move_zeroes(a)
    print(a)  # expected [1, 3, 12, 0, 0]
"""),

    (344, "reverse-string", "Reverse String", "Easy", "Two pointers in place",
     "Reverse a list of characters in place.",
     "Swap s[i] and s[n-1-i] until i >= n-1-i.",
     """from typing import List


def reverse_string(s: List[str]) -> None:
    # Your code here (modify in place)
    pass


if __name__ == "__main__":
    a = ["h", "e", "l", "l", "o"]
    reverse_string(a)
    print(a)  # expected ['o', 'l', 'l', 'e', 'h']
"""),

    (543, "diameter-of-binary-tree", "Diameter of Binary Tree", "Easy", "DFS with side-effect",
     "Return the length (in edges) of the longest path between any two nodes.",
     "Recurse height from each node; at each node, best = left_h + right_h (passing through). Track global max.",
     """from _common import TreeNode, build_tree


def diameter_of_binary_tree(root: TreeNode) -> int:
    # Your code here
    pass


if __name__ == "__main__":
    print(diameter_of_binary_tree(build_tree([1, 2, 3, 4, 5])))  # expected 3
"""),

    (876, "middle-of-the-linked-list", "Middle of the Linked List", "Easy", "Slow/fast pointers",
     "Return the middle node of a linked list. For even length, return the second middle.",
     "slow by 1, fast by 2. When fast hits end, slow is at middle.",
     """from _common import ListNode, build, to_list


def middle_node(head: ListNode) -> ListNode:
    # Your code here
    pass


if __name__ == "__main__":
    print(to_list(middle_node(build([1, 2, 3, 4, 5]))))     # expected [3,4,5]
    print(to_list(middle_node(build([1, 2, 3, 4, 5, 6]))))  # expected [4,5,6]
"""),

    # ========================= MEDIUM =========================
    (2, "add-two-numbers", "Add Two Numbers", "Medium", "Linked-list digit arithmetic",
     "Two linked lists represent non-negative integers in REVERSE order. Return the sum as a linked list.",
     "Walk both, track carry. Dummy head simplifies the result.",
     """from _common import ListNode, build, to_list


def add_two_numbers(l1: ListNode, l2: ListNode) -> ListNode:
    # Your code here
    pass


if __name__ == "__main__":
    print(to_list(add_two_numbers(build([2, 4, 3]), build([5, 6, 4]))))  # expected [7,0,8]
"""),

    (3, "longest-substring-without-repeating-characters", "Longest Substring Without Repeating Characters", "Medium", "Sliding window + hashmap",
     "Return the length of the longest substring without repeating characters.",
     "Variable window; move right, shrink left when a dup appears. Track last-seen index per char.",
     """def length_of_longest_substring(s: str) -> int:
    # Your code here
    pass


if __name__ == "__main__":
    print(length_of_longest_substring("abcabcbb"))  # expected 3
    print(length_of_longest_substring("pwwkew"))    # expected 3
"""),

    (5, "longest-palindromic-substring", "Longest Palindromic Substring", "Medium", "Expand around center",
     "Return the longest palindromic substring of s.",
     "For each index, expand around center (two cases: odd and even length). Track best.",
     """def longest_palindrome(s: str) -> str:
    # Your code here
    pass


if __name__ == "__main__":
    print(longest_palindrome("babad"))  # expected "bab" or "aba"
    print(longest_palindrome("cbbd"))   # expected "bb"
"""),

    (11, "container-with-most-water", "Container With Most Water", "Medium", "Two pointers",
     "Given heights[], find two lines that form the largest water container.",
     "Opposite-end pointers; area = (right-left) * min(h[left], h[right]). Move the shorter side inward.",
     """from typing import List


def max_area(heights: List[int]) -> int:
    # Your code here
    pass


if __name__ == "__main__":
    print(max_area([1, 8, 6, 2, 5, 4, 8, 3, 7]))  # expected 49
"""),

    (15, "3sum", "3Sum", "Medium", "Sort + two pointers",
     "All unique triplets [a, b, c] with a+b+c == 0.",
     "Sort. Fix i; two-pointer on the rest. Dedupe i, and dedupe left/right after finding a match.",
     """from typing import List


def three_sum(nums: List[int]) -> List[List[int]]:
    # Your code here
    pass


if __name__ == "__main__":
    print(three_sum([-1, 0, 1, 2, -1, -4]))  # expected [[-1,-1,2],[-1,0,1]]
"""),

    (17, "letter-combinations-of-a-phone-number", "Letter Combinations of a Phone Number", "Medium", "Backtracking",
     "Given digits 2-9, return all possible letter combos from the phone mapping.",
     "Map digit -> letters. Recurse by digit; at each, branch on each letter.",
     """from typing import List


def letter_combinations(digits: str) -> List[str]:
    # Your code here
    pass


if __name__ == "__main__":
    print(letter_combinations("23"))  # expected ["ad","ae","af","bd","be","bf","cd","ce","cf"]
"""),

    (19, "remove-nth-node-from-end-of-list", "Remove Nth Node From End of List", "Medium", "Two pointers with gap",
     "Remove the nth node from the end of a linked list.",
     "Advance fast by n, then move slow and fast together. slow lands just before the target.",
     """from _common import ListNode, build, to_list


def remove_nth_from_end(head: ListNode, n: int) -> ListNode:
    # Your code here
    pass


if __name__ == "__main__":
    print(to_list(remove_nth_from_end(build([1, 2, 3, 4, 5]), 2)))  # expected [1,2,3,5]
"""),

    (22, "generate-parentheses", "Generate Parentheses", "Medium", "Backtracking",
     "Generate all valid combinations of n pairs of parentheses.",
     "Backtrack with counts of '(' and ')' remaining. Only add ')' when opens placed > closes placed.",
     """from typing import List


def generate_parenthesis(n: int) -> List[str]:
    # Your code here
    pass


if __name__ == "__main__":
    print(generate_parenthesis(3))  # expected ["((()))","(()())","(())()","()(())","()()()"]
"""),

    (33, "search-in-rotated-sorted-array", "Search in Rotated Sorted Array", "Medium", "Modified binary search",
     "Rotated sorted array (no duplicates). Return index of target, or -1.",
     "Binary search. Figure out which half is sorted, then decide which half to search.",
     """from typing import List


def search(nums: List[int], target: int) -> int:
    # Your code here
    pass


if __name__ == "__main__":
    print(search([4, 5, 6, 7, 0, 1, 2], 0))  # expected 4
    print(search([4, 5, 6, 7, 0, 1, 2], 3))  # expected -1
"""),

    (34, "find-first-and-last-position-of-element-in-sorted-array", "Find First and Last Position", "Medium", "Boundary binary search",
     "Return [first_index, last_index] of target in a sorted array, or [-1, -1].",
     "Two binary searches: leftmost and rightmost.",
     """from typing import List


def search_range(nums: List[int], target: int) -> List[int]:
    # Your code here
    pass


if __name__ == "__main__":
    print(search_range([5, 7, 7, 8, 8, 10], 8))  # expected [3, 4]
    print(search_range([5, 7, 7, 8, 8, 10], 6))  # expected [-1, -1]
"""),

    (39, "combination-sum", "Combination Sum", "Medium", "Backtracking",
     "Return all unique combinations of candidates summing to target. Reuse allowed.",
     "Sort, backtrack with a start index. From each pick, continue from the same index.",
     """from typing import List


def combination_sum(candidates: List[int], target: int) -> List[List[int]]:
    # Your code here
    pass


if __name__ == "__main__":
    print(combination_sum([2, 3, 6, 7], 7))  # expected [[2,2,3],[7]]
"""),

    (46, "permutations", "Permutations", "Medium", "Backtracking",
     "Return all permutations of a list of distinct ints.",
     "Backtrack: pick an unused element, mark used, recurse, unmark.",
     """from typing import List


def permute(nums: List[int]) -> List[List[int]]:
    # Your code here
    pass


if __name__ == "__main__":
    print(permute([1, 2, 3]))  # expected 6 permutations
"""),

    (48, "rotate-image", "Rotate Image", "Medium", "Transpose + reverse",
     "Rotate an n x n matrix 90 degrees clockwise, in place.",
     "Transpose (swap across the diagonal), then reverse each row.",
     """from typing import List


def rotate(matrix: List[List[int]]) -> None:
    # Your code here (modify in place)
    pass


if __name__ == "__main__":
    m = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]
    rotate(m)
    print(m)  # expected [[7,4,1],[8,5,2],[9,6,3]]
"""),

    (49, "group-anagrams", "Group Anagrams", "Medium", "Hashmap with canonical key",
     "Group strings that are anagrams of each other.",
     "Key each string by sorted(s) or a 26-count tuple; group in a dict.",
     """from typing import List


def group_anagrams(strs: List[str]) -> List[List[str]]:
    # Your code here
    pass


if __name__ == "__main__":
    print(group_anagrams(["eat", "tea", "tan", "ate", "nat", "bat"]))
"""),

    (50, "powx-n", "Pow(x, n)", "Medium", "Fast exponentiation",
     "Implement pow(x, n) in O(log n).",
     "Recursive halving: pow(x, n) = pow(x*x, n//2) * (x if n odd). Handle negative n.",
     """def my_pow(x: float, n: int) -> float:
    # Your code here
    pass


if __name__ == "__main__":
    print(my_pow(2.0, 10))   # expected 1024.0
    print(my_pow(2.0, -2))   # expected 0.25
"""),

    (53, "maximum-subarray", "Maximum Subarray", "Medium", "Kadane's",
     "Find the contiguous subarray with the largest sum.",
     "cur = max(x, cur + x); best = max(best, cur).",
     """from typing import List


def max_subarray(nums: List[int]) -> int:
    # Your code here
    pass


if __name__ == "__main__":
    print(max_subarray([-2, 1, -3, 4, -1, 2, 1, -5, 4]))  # expected 6
"""),

    (54, "spiral-matrix", "Spiral Matrix", "Medium", "Layer-by-layer",
     "Return matrix elements in spiral order.",
     "Four pointers (top, bottom, left, right). Walk right, down, left, up; shrink bounds.",
     """from typing import List


def spiral_order(matrix: List[List[int]]) -> List[int]:
    # Your code here
    pass


if __name__ == "__main__":
    print(spiral_order([[1, 2, 3], [4, 5, 6], [7, 8, 9]]))  # expected [1,2,3,6,9,8,7,4,5]
"""),

    (55, "jump-game", "Jump Game", "Medium", "Greedy",
     "From index 0, nums[i] is max jump length. Can you reach the last index?",
     "Track the furthest reachable index as you scan; return False if i > reach.",
     """from typing import List


def can_jump(nums: List[int]) -> bool:
    # Your code here
    pass


if __name__ == "__main__":
    print(can_jump([2, 3, 1, 1, 4]))  # expected True
    print(can_jump([3, 2, 1, 0, 4]))  # expected False
"""),

    (56, "merge-intervals", "Merge Intervals", "Medium", "Sort by start",
     "Merge all overlapping intervals.",
     "Sort by start. Walk; if current.start <= last.end, extend last.end; else append.",
     """from typing import List


def merge_intervals(intervals: List[List[int]]) -> List[List[int]]:
    # Your code here
    pass


if __name__ == "__main__":
    print(merge_intervals([[1, 3], [2, 6], [8, 10], [15, 18]]))  # expected [[1,6],[8,10],[15,18]]
"""),

    (62, "unique-paths", "Unique Paths", "Medium", "DP (combinatorics)",
     "m x n grid, start top-left, end bottom-right. Only right/down moves. How many paths?",
     "dp[i][j] = dp[i-1][j] + dp[i][j-1]. Or C(m+n-2, m-1).",
     """def unique_paths(m: int, n: int) -> int:
    # Your code here
    pass


if __name__ == "__main__":
    print(unique_paths(3, 7))  # expected 28
"""),

    (71, "simplify-path", "Simplify Path", "Medium", "Stack",
     "Simplify a Unix-style absolute path.",
     "Split by '/'. For each part: '' or '.' ignore; '..' pop; else push. Join with '/'.",
     """def simplify_path(path: str) -> str:
    # Your code here
    pass


if __name__ == "__main__":
    print(simplify_path("/home/"))        # expected "/home"
    print(simplify_path("/a/./b/../../c/"))  # expected "/c"
"""),

    (73, "set-matrix-zeroes", "Set Matrix Zeroes", "Medium", "Use first row/col as markers",
     "If a cell is 0, zero its entire row and column. In place, O(1) extra space.",
     "Use first row and column as marker arrays; handle the two origin flags separately.",
     """from typing import List


def set_zeroes(matrix: List[List[int]]) -> None:
    # Your code here (modify in place)
    pass


if __name__ == "__main__":
    m = [[1, 1, 1], [1, 0, 1], [1, 1, 1]]
    set_zeroes(m)
    print(m)  # expected [[1,0,1],[0,0,0],[1,0,1]]
"""),

    (75, "sort-colors", "Sort Colors", "Medium", "Dutch national flag (3-way)",
     "Sort an array of 0s, 1s, 2s in place, one pass.",
     "Three pointers: low, mid, high. Swap 0s to low side, 2s to high side; mid walks.",
     """from typing import List


def sort_colors(nums: List[int]) -> None:
    # Your code here (modify in place)
    pass


if __name__ == "__main__":
    a = [2, 0, 2, 1, 1, 0]
    sort_colors(a)
    print(a)  # expected [0, 0, 1, 1, 2, 2]
"""),

    (79, "word-search", "Word Search", "Medium", "DFS + backtracking on grid",
     "Does word exist in the board as a path of adjacent cells (no reuse)?",
     "DFS from each start cell; mark visited; unmark on backtrack.",
     """from typing import List


def exist(board: List[List[str]], word: str) -> bool:
    # Your code here
    pass


if __name__ == "__main__":
    b = [["A","B","C","E"],["S","F","C","S"],["A","D","E","E"]]
    print(exist(b, "ABCCED"))  # expected True
    print(exist(b, "ABCB"))    # expected False
"""),

    (91, "decode-ways", "Decode Ways", "Medium", "DP",
     "'A'=1, 'B'=2, ..., 'Z'=26. How many ways to decode a digit string?",
     "dp[i] = dp[i-1] (if digit valid) + dp[i-2] (if two-digit in [10,26]).",
     """def num_decodings(s: str) -> int:
    # Your code here
    pass


if __name__ == "__main__":
    print(num_decodings("12"))    # expected 2
    print(num_decodings("226"))   # expected 3
    print(num_decodings("06"))    # expected 0
"""),

    (98, "validate-binary-search-tree", "Validate Binary Search Tree", "Medium", "DFS with bounds",
     "Is the tree a valid BST?",
     "Recurse with (lo, hi) bounds; each node must satisfy lo < node.val < hi.",
     """from _common import TreeNode, build_tree


def is_valid_bst(root: TreeNode) -> bool:
    # Your code here
    pass


if __name__ == "__main__":
    print(is_valid_bst(build_tree([2, 1, 3])))         # expected True
    print(is_valid_bst(build_tree([5, 1, 4, None, None, 3, 6])))  # expected False
"""),

    (102, "binary-tree-level-order-traversal", "Binary Tree Level Order Traversal", "Medium", "BFS",
     "Return node values level by level, top to bottom.",
     "BFS with a queue; batch nodes by level length.",
     """from typing import List
from _common import TreeNode, build_tree


def level_order(root: TreeNode) -> List[List[int]]:
    # Your code here
    pass


if __name__ == "__main__":
    print(level_order(build_tree([3, 9, 20, None, None, 15, 7])))  # expected [[3],[9,20],[15,7]]
"""),

    (139, "word-break", "Word Break", "Medium", "DP",
     "Can s be segmented into space-separated words from the dict?",
     "dp[i] = True if any j < i has dp[j] and s[j:i] in words.",
     """from typing import List


def word_break(s: str, word_dict: List[str]) -> bool:
    # Your code here
    pass


if __name__ == "__main__":
    print(word_break("leetcode", ["leet", "code"]))              # expected True
    print(word_break("applepenapple", ["apple", "pen"]))         # expected True
    print(word_break("catsandog", ["cats","dog","sand","and","cat"]))  # expected False
"""),

    (146, "lru-cache", "LRU Cache", "Medium", "Hashmap + doubly linked list",
     "Design an LRU cache with O(1) get and put.",
     "Dict maps key -> node; doubly linked list holds recency order. Move-to-front on access.",
     """class LRUCache:
    def __init__(self, capacity: int):
        pass

    def get(self, key: int) -> int:
        pass

    def put(self, key: int, value: int) -> None:
        pass


if __name__ == "__main__":
    c = LRUCache(2)
    c.put(1, 1); c.put(2, 2)
    print(c.get(1))      # expected 1
    c.put(3, 3)          # evicts 2
    print(c.get(2))      # expected -1
    c.put(4, 4)          # evicts 1
    print(c.get(1))      # expected -1
    print(c.get(3), c.get(4))  # expected 3 4
"""),

    (152, "maximum-product-subarray", "Maximum Product Subarray", "Medium", "Track min and max",
     "Contiguous subarray with the largest product.",
     "Track running max and min (negatives flip signs). cur_max = max(x, x*prev_max, x*prev_min).",
     """from typing import List


def max_product(nums: List[int]) -> int:
    # Your code here
    pass


if __name__ == "__main__":
    print(max_product([2, 3, -2, 4]))   # expected 6
    print(max_product([-2, 0, -1]))     # expected 0
"""),

    (153, "find-minimum-in-rotated-sorted-array", "Find Minimum in Rotated Sorted Array", "Medium", "Binary search",
     "Return the minimum of a rotated sorted array (no duplicates).",
     "Binary search; compare mid with right. If nums[mid] > nums[right], min is in right half.",
     """from typing import List


def find_min(nums: List[int]) -> int:
    # Your code here
    pass


if __name__ == "__main__":
    print(find_min([3, 4, 5, 1, 2]))      # expected 1
    print(find_min([4, 5, 6, 7, 0, 1, 2]))  # expected 0
"""),

    (199, "binary-tree-right-side-view", "Binary Tree Right Side View", "Medium", "BFS last per level",
     "Return nodes visible from the right side of the tree, top to bottom.",
     "BFS level order; last node of each level goes in the answer.",
     """from typing import List
from _common import TreeNode, build_tree


def right_side_view(root: TreeNode) -> List[int]:
    # Your code here
    pass


if __name__ == "__main__":
    print(right_side_view(build_tree([1, 2, 3, None, 5, None, 4])))  # expected [1,3,4]
"""),

    (200, "number-of-islands", "Number of Islands", "Medium", "DFS/BFS on grid",
     "Count islands of '1's (4-connected) in a grid.",
     "On each '1', DFS/BFS flood-fill it to '0'; count how many times you start.",
     """from typing import List


def num_islands(grid: List[List[str]]) -> int:
    # Your code here
    pass


if __name__ == "__main__":
    g = [["1","1","0","0","0"],
         ["1","1","0","0","0"],
         ["0","0","1","0","0"],
         ["0","0","0","1","1"]]
    print(num_islands(g))  # expected 3
"""),

    (207, "course-schedule", "Course Schedule", "Medium", "Topological sort / cycle detection",
     "n courses, prerequisites. Can you finish all?",
     "Build graph; detect cycle with DFS coloring, or do Kahn's (BFS on indegrees).",
     """from typing import List


def can_finish(num_courses: int, prerequisites: List[List[int]]) -> bool:
    # Your code here
    pass


if __name__ == "__main__":
    print(can_finish(2, [[1, 0]]))          # expected True
    print(can_finish(2, [[1, 0], [0, 1]]))  # expected False
"""),

    (208, "implement-trie-prefix-tree", "Implement Trie", "Medium", "Trie",
     "Implement insert / search / startsWith.",
     "Dict-of-dicts per char with an is_end flag.",
     """class Trie:
    def __init__(self):
        pass

    def insert(self, word: str) -> None:
        pass

    def search(self, word: str) -> bool:
        pass

    def startsWith(self, prefix: str) -> bool:
        pass


if __name__ == "__main__":
    t = Trie()
    t.insert("apple")
    print(t.search("apple"))     # expected True
    print(t.search("app"))       # expected False
    print(t.startsWith("app"))   # expected True
"""),

    (215, "kth-largest-element-in-an-array", "Kth Largest Element in an Array", "Medium", "Heap or quickselect",
     "Return the k-th largest element in an unsorted array.",
     "Min-heap of size k, OR quickselect partition. heapq.nlargest(k, nums)[-1] is fine.",
     """from typing import List


def find_kth_largest(nums: List[int], k: int) -> int:
    # Your code here
    pass


if __name__ == "__main__":
    print(find_kth_largest([3, 2, 1, 5, 6, 4], 2))        # expected 5
    print(find_kth_largest([3, 2, 3, 1, 2, 4, 5, 5, 6], 4))  # expected 4
"""),

    (221, "maximal-square", "Maximal Square", "Medium", "DP",
     "Largest square of '1's in a binary matrix; return its area.",
     "dp[i][j] = min(dp[i-1][j-1], dp[i-1][j], dp[i][j-1]) + 1 if cell is '1'.",
     """from typing import List


def maximal_square(matrix: List[List[str]]) -> int:
    # Your code here
    pass


if __name__ == "__main__":
    m = [["1","0","1","0","0"],
         ["1","0","1","1","1"],
         ["1","1","1","1","1"],
         ["1","0","0","1","0"]]
    print(maximal_square(m))  # expected 4
"""),

    (227, "basic-calculator-ii", "Basic Calculator II", "Medium", "Stack",
     "Evaluate a string with + - * / and non-negative ints (no parens). Integer division truncates toward zero.",
     "Walk tokens with a running number and a prev-op; push onto a stack, combining on * / immediately.",
     """def calculate(s: str) -> int:
    # Your code here
    pass


if __name__ == "__main__":
    print(calculate("3+2*2"))   # expected 7
    print(calculate(" 3/2 "))   # expected 1
    print(calculate("3+5 / 2")) # expected 5
"""),

    (230, "kth-smallest-element-in-a-bst", "Kth Smallest Element in a BST", "Medium", "Inorder traversal",
     "Return the k-th smallest value in a BST.",
     "Iterative inorder with a stack; count nodes and stop at k.",
     """from _common import TreeNode, build_tree


def kth_smallest(root: TreeNode, k: int) -> int:
    # Your code here
    pass


if __name__ == "__main__":
    print(kth_smallest(build_tree([3, 1, 4, None, 2]), 1))  # expected 1
"""),

    (236, "lowest-common-ancestor-of-a-binary-tree", "Lowest Common Ancestor of Binary Tree", "Medium", "DFS recursion",
     "Return the LCA of two nodes p and q in a binary tree.",
     "Recurse; if node is p or q, return it. If both sides return non-null, this node is LCA.",
     """from _common import TreeNode, build_tree


def lowest_common_ancestor(root: TreeNode, p: TreeNode, q: TreeNode) -> TreeNode:
    # Your code here
    pass


if __name__ == "__main__":
    t = build_tree([3, 5, 1, 6, 2, 0, 8, None, None, 7, 4])
    print(lowest_common_ancestor(t, t.left, t.right).val)  # expected 3
"""),

    (238, "product-of-array-except-self", "Product of Array Except Self", "Medium", "Prefix + suffix pass",
     "Return arr where arr[i] = product of all nums except nums[i]. No division. O(n).",
     "Left pass fills prefix products; right pass multiplies in suffix products.",
     """from typing import List


def product_except_self(nums: List[int]) -> List[int]:
    # Your code here
    pass


if __name__ == "__main__":
    print(product_except_self([1, 2, 3, 4]))  # expected [24,12,8,6]
"""),

    (253, "meeting-rooms-ii", "Meeting Rooms II", "Medium", "Heap / sweep line",
     "Minimum number of meeting rooms required.",
     "Sort by start; min-heap of end times. If earliest end <= current start, reuse.",
     """from typing import List


def min_meeting_rooms(intervals: List[List[int]]) -> int:
    # Your code here
    pass


if __name__ == "__main__":
    print(min_meeting_rooms([[0, 30], [5, 10], [15, 20]]))  # expected 2
"""),

    (300, "longest-increasing-subsequence", "Longest Increasing Subsequence", "Medium", "Patience sort / binary search",
     "Return length of the longest STRICTLY increasing subsequence. O(n log n).",
     "Maintain tails[]; for each x, bisect_left in tails and replace/append.",
     """from typing import List


def length_of_lis(nums: List[int]) -> int:
    # Your code here
    pass


if __name__ == "__main__":
    print(length_of_lis([10, 9, 2, 5, 3, 7, 101, 18]))  # expected 4
"""),

    (322, "coin-change", "Coin Change", "Medium", "Unbounded knapsack DP",
     "Fewest coins to make amount. -1 if impossible.",
     "dp[a] = min(dp[a-c] + 1 for c in coins). Base dp[0]=0.",
     """from typing import List


def coin_change(coins: List[int], amount: int) -> int:
    # Your code here
    pass


if __name__ == "__main__":
    print(coin_change([1, 2, 5], 11))  # expected 3
    print(coin_change([2], 3))         # expected -1
"""),

    (347, "top-k-frequent-elements", "Top K Frequent Elements", "Medium", "Heap / bucket sort",
     "Return the k most frequent elements.",
     "Counter then heapq.nlargest(k, counter, key=counter.get). Or bucket sort by frequency for O(n).",
     """from typing import List


def top_k_frequent(nums: List[int], k: int) -> List[int]:
    # Your code here
    pass


if __name__ == "__main__":
    print(top_k_frequent([1, 1, 1, 2, 2, 3], 2))  # expected [1, 2]
"""),

    (560, "subarray-sum-equals-k", "Subarray Sum Equals K", "Medium", "Prefix sum + hashmap",
     "Count contiguous subarrays with sum equal to k.",
     "Keep a hashmap of prefix_sum -> count. For each prefix p, add counts of (p - k).",
     """from typing import List


def subarray_sum(nums: List[int], k: int) -> int:
    # Your code here
    pass


if __name__ == "__main__":
    print(subarray_sum([1, 1, 1], 2))        # expected 2
    print(subarray_sum([1, 2, 3], 3))        # expected 2
"""),

    (621, "task-scheduler", "Task Scheduler", "Medium", "Greedy / math",
     "CPU tasks with cooldown n between same letters. Return min intervals.",
     "Count the max-frequency tasks. formula: max(len(tasks), (max_freq - 1) * (n + 1) + how_many_at_max_freq).",
     """from typing import List


def least_interval(tasks: List[str], n: int) -> int:
    # Your code here
    pass


if __name__ == "__main__":
    print(least_interval(["A","A","A","B","B","B"], 2))  # expected 8
"""),

    (695, "max-area-of-island", "Max Area of Island", "Medium", "DFS/BFS",
     "Return the area of the largest island of 1s.",
     "DFS each unvisited '1', return its size; track max.",
     """from typing import List


def max_area_of_island(grid: List[List[int]]) -> int:
    # Your code here
    pass


if __name__ == "__main__":
    g = [[0,0,1,0,0,0,0,1,0,0,0,0,0],
         [0,0,0,0,0,0,0,1,1,1,0,0,0],
         [0,1,1,0,1,0,0,0,0,0,0,0,0],
         [0,1,0,0,1,1,0,0,1,0,1,0,0],
         [0,1,0,0,1,1,0,0,1,1,1,0,0],
         [0,0,0,0,0,0,0,0,0,0,1,0,0],
         [0,0,0,0,0,0,0,1,1,1,0,0,0],
         [0,0,0,0,0,0,0,1,1,0,0,0,0]]
    print(max_area_of_island(g))  # expected 6
"""),

    (739, "daily-temperatures", "Daily Temperatures", "Medium", "Monotonic stack",
     "For each day, how many days until a warmer temperature?",
     "Monotonic decreasing stack of indices; pop while current > stack top.",
     """from typing import List


def daily_temperatures(temperatures: List[int]) -> List[int]:
    # Your code here
    pass


if __name__ == "__main__":
    print(daily_temperatures([73, 74, 75, 71, 69, 72, 76, 73]))  # expected [1,1,4,2,1,1,0,0]
"""),

    (973, "k-closest-points-to-origin", "K Closest Points to Origin", "Medium", "Max-heap / quickselect",
     "Return the k closest points to the origin.",
     "Max-heap of size k by -(x^2+y^2), OR quickselect for O(n) average.",
     """from typing import List


def k_closest(points: List[List[int]], k: int) -> List[List[int]]:
    # Your code here
    pass


if __name__ == "__main__":
    print(k_closest([[1, 3], [-2, 2]], 1))  # expected [[-2, 2]]
"""),

    (994, "rotting-oranges", "Rotting Oranges", "Medium", "Multi-source BFS",
     "Grid of oranges (2 rotten, 1 fresh, 0 empty). Minutes until all fresh rot, or -1.",
     "Multi-source BFS from every rotten cell at t=0.",
     """from typing import List


def oranges_rotting(grid: List[List[int]]) -> int:
    # Your code here
    pass


if __name__ == "__main__":
    print(oranges_rotting([[2, 1, 1], [1, 1, 0], [0, 1, 1]]))  # expected 4
"""),

    # ========================= HARD =========================
    (4, "median-of-two-sorted-arrays", "Median of Two Sorted Arrays", "Hard", "Binary search on partition",
     "Return the median of the combined sorted arrays in O(log(min(m, n))).",
     "Binary search the partition in the smaller array so that left_half and right_half balance.",
     """from typing import List


def find_median_sorted_arrays(nums1: List[int], nums2: List[int]) -> float:
    # Your code here
    pass


if __name__ == "__main__":
    print(find_median_sorted_arrays([1, 3], [2]))      # expected 2.0
    print(find_median_sorted_arrays([1, 2], [3, 4]))   # expected 2.5
"""),

    (10, "regular-expression-matching", "Regular Expression Matching", "Hard", "DP",
     "Support '.' and '*'. Match the whole string.",
     "dp[i][j] = True if s[:i] matches p[:j]. '*' means 'match zero of preceding' OR 'match one more'.",
     """def is_match(s: str, p: str) -> bool:
    # Your code here
    pass


if __name__ == "__main__":
    print(is_match("aa", "a*"))     # expected True
    print(is_match("ab", ".*"))     # expected True
    print(is_match("mississippi", "mis*is*p*."))  # expected False
"""),

    (23, "merge-k-sorted-lists", "Merge k Sorted Lists", "Hard", "Min-heap or divide and conquer",
     "Merge k sorted linked lists into one sorted list.",
     "Push (val, idx, node) tuples into a min-heap; pop + advance. O(N log k).",
     """from typing import List
from _common import ListNode, build, to_list


def merge_k_lists(lists: List[ListNode]) -> ListNode:
    # Your code here
    pass


if __name__ == "__main__":
    ls = [build([1, 4, 5]), build([1, 3, 4]), build([2, 6])]
    print(to_list(merge_k_lists(ls)))  # expected [1,1,2,3,4,4,5,6]
"""),

    (25, "reverse-nodes-in-k-group", "Reverse Nodes in k-Group", "Hard", "Linked-list segment reversal",
     "Reverse nodes of a linked list in groups of k. Leftover at the end stays as-is.",
     "Check that k nodes remain; reverse the next k; link tail of new segment to the recursive result.",
     """from _common import ListNode, build, to_list


def reverse_k_group(head: ListNode, k: int) -> ListNode:
    # Your code here
    pass


if __name__ == "__main__":
    print(to_list(reverse_k_group(build([1, 2, 3, 4, 5]), 2)))  # expected [2,1,4,3,5]
    print(to_list(reverse_k_group(build([1, 2, 3, 4, 5]), 3)))  # expected [3,2,1,4,5]
"""),

    (32, "longest-valid-parentheses", "Longest Valid Parentheses", "Hard", "Stack of indices / DP",
     "Length of the longest valid parentheses substring.",
     "Stack of indices; push -1 as base. On '(': push index. On ')': pop; if empty push index; else length = i - stack[-1].",
     """def longest_valid_parentheses(s: str) -> int:
    # Your code here
    pass


if __name__ == "__main__":
    print(longest_valid_parentheses("(()"))         # expected 2
    print(longest_valid_parentheses(")()())"))      # expected 4
"""),

    (41, "first-missing-positive", "First Missing Positive", "Hard", "Cyclic sort / index as hash",
     "Find the smallest missing positive integer. O(n) time, O(1) extra space.",
     "Place each number at index value-1 by swapping; then scan for the first i where nums[i] != i+1.",
     """from typing import List


def first_missing_positive(nums: List[int]) -> int:
    # Your code here
    pass


if __name__ == "__main__":
    print(first_missing_positive([1, 2, 0]))      # expected 3
    print(first_missing_positive([3, 4, -1, 1]))  # expected 2
"""),

    (42, "trapping-rain-water", "Trapping Rain Water", "Hard", "Two pointers with running max",
     "Given heights, compute trapped water.",
     "Two pointers; track left_max and right_max; move the shorter side and accumulate water.",
     """from typing import List


def trap(height: List[int]) -> int:
    # Your code here
    pass


if __name__ == "__main__":
    print(trap([0, 1, 0, 2, 1, 0, 1, 3, 2, 1, 2, 1]))  # expected 6
"""),

    (72, "edit-distance", "Edit Distance", "Hard", "DP",
     "Minimum edits (insert/delete/replace) to turn word1 into word2.",
     "dp[i][j] = min(replace, insert, delete) + 1, or dp[i-1][j-1] if chars match.",
     """def min_distance(word1: str, word2: str) -> int:
    # Your code here
    pass


if __name__ == "__main__":
    print(min_distance("horse", "ros"))        # expected 3
    print(min_distance("intention", "execution"))  # expected 5
"""),

    (76, "minimum-window-substring", "Minimum Window Substring", "Hard", "Sliding window",
     "Smallest substring of s that contains every char of t (with multiplicity).",
     "Variable window with a counter; expand right until all needs met; then shrink left.",
     """def min_window(s: str, t: str) -> str:
    # Your code here
    pass


if __name__ == "__main__":
    print(min_window("ADOBECODEBANC", "ABC"))  # expected "BANC"
"""),

    (84, "largest-rectangle-in-histogram", "Largest Rectangle in Histogram", "Hard", "Monotonic stack",
     "Largest rectangle in a histogram of bar heights.",
     "Stack of indices with non-decreasing heights; on a shorter bar, pop and compute width = i - stack[-1] - 1.",
     """from typing import List


def largest_rectangle_area(heights: List[int]) -> int:
    # Your code here
    pass


if __name__ == "__main__":
    print(largest_rectangle_area([2, 1, 5, 6, 2, 3]))  # expected 10
"""),

    (124, "binary-tree-maximum-path-sum", "Binary Tree Maximum Path Sum", "Hard", "DFS with side-effect",
     "Any path (sequence of connected nodes, each used once). Max path sum.",
     "At each node compute gain (max contribution going up). Track global best = node + max(0, left) + max(0, right).",
     """from _common import TreeNode, build_tree


def max_path_sum(root: TreeNode) -> int:
    # Your code here
    pass


if __name__ == "__main__":
    print(max_path_sum(build_tree([-10, 9, 20, None, None, 15, 7])))  # expected 42
"""),

    (127, "word-ladder", "Word Ladder", "Hard", "BFS",
     "Transform beginWord to endWord one letter at a time; each intermediate must be in wordList. Return shortest length.",
     "BFS. Pre-index by wildcard patterns ('h*t', '*ot', ...) for O(1) neighbors.",
     """from typing import List


def ladder_length(begin_word: str, end_word: str, word_list: List[str]) -> int:
    # Your code here
    pass


if __name__ == "__main__":
    print(ladder_length("hit", "cog", ["hot","dot","dog","lot","log","cog"]))  # expected 5
"""),

    (212, "word-search-ii", "Word Search II", "Hard", "Trie + DFS",
     "Return every word from the dictionary that appears in the board.",
     "Build a trie of the words; DFS the board, walking the trie.",
     """from typing import List


def find_words(board: List[List[str]], words: List[str]) -> List[str]:
    # Your code here
    pass


if __name__ == "__main__":
    b = [["o","a","a","n"],["e","t","a","e"],["i","h","k","r"],["i","f","l","v"]]
    print(find_words(b, ["oath","pea","eat","rain"]))  # expected ["oath","eat"]
"""),

    (239, "sliding-window-maximum", "Sliding Window Maximum", "Hard", "Monotonic deque",
     "Return the max in each window of size k.",
     "Deque of indices, values strictly decreasing. Pop from back while < current; pop from front if out of window.",
     """from typing import List


def max_sliding_window(nums: List[int], k: int) -> List[int]:
    # Your code here
    pass


if __name__ == "__main__":
    print(max_sliding_window([1, 3, -1, -3, 5, 3, 6, 7], 3))  # expected [3,3,5,5,6,7]
"""),

    (273, "integer-to-english-words", "Integer to English Words", "Hard", "Chunking",
     "Convert a non-negative integer to English words (thousand/million/billion grouping).",
     "Split into 3-digit groups; recursive helper for 0-999; append scale word.",
     """def number_to_words(num: int) -> str:
    # Your code here
    pass


if __name__ == "__main__":
    print(number_to_words(123))        # expected "One Hundred Twenty Three"
    print(number_to_words(12345))      # expected "Twelve Thousand Three Hundred Forty Five"
    print(number_to_words(1234567))    # expected "One Million Two Hundred Thirty Four Thousand Five Hundred Sixty Seven"
"""),

    (295, "find-median-from-data-stream", "Find Median from Data Stream", "Hard", "Two heaps",
     "Add nums; return median at any time.",
     "Max-heap (lower half) and min-heap (upper half). Keep sizes within 1; median is top of larger or average of tops.",
     """class MedianFinder:
    def __init__(self):
        pass

    def add_num(self, num: int) -> None:
        pass

    def find_median(self) -> float:
        pass


if __name__ == "__main__":
    mf = MedianFinder()
    mf.add_num(1); mf.add_num(2)
    print(mf.find_median())  # expected 1.5
    mf.add_num(3)
    print(mf.find_median())  # expected 2
"""),

    (297, "serialize-and-deserialize-binary-tree", "Serialize and Deserialize Binary Tree", "Hard", "Preorder with nulls",
     "Design serialize() / deserialize() for a binary tree.",
     "Preorder traversal with '#' for None; deserialize with an iterator consuming tokens.",
     """from _common import TreeNode, build_tree


class Codec:
    def serialize(self, root: TreeNode) -> str:
        pass

    def deserialize(self, data: str) -> TreeNode:
        pass


if __name__ == "__main__":
    c = Codec()
    t = build_tree([1, 2, 3, None, None, 4, 5])
    s = c.serialize(t)
    print(s)
    print(c.deserialize(s).val)  # expected 1
"""),

    (329, "longest-increasing-path-in-a-matrix", "Longest Increasing Path in a Matrix", "Hard", "DFS + memo",
     "Longest strictly increasing path in a matrix (4 directions).",
     "DFS from every cell with memo on best path from that cell.",
     """from typing import List


def longest_increasing_path(matrix: List[List[int]]) -> int:
    # Your code here
    pass


if __name__ == "__main__":
    print(longest_increasing_path([[9, 9, 4], [6, 6, 8], [2, 1, 1]]))  # expected 4
"""),

    (378, "kth-smallest-element-in-a-sorted-matrix", "Kth Smallest in Sorted Matrix", "Hard", "Binary search on value",
     "Matrix sorted rows and columns. Find k-th smallest. O(n log(max-min)).",
     "Binary search over value range; count how many <= mid using sorted-row property.",
     """from typing import List


def kth_smallest_matrix(matrix: List[List[int]], k: int) -> int:
    # Your code here
    pass


if __name__ == "__main__":
    print(kth_smallest_matrix([[1, 5, 9], [10, 11, 13], [12, 13, 15]], 8))  # expected 13
"""),

    (460, "lfu-cache", "LFU Cache", "Hard", "Hashmap of doubly-linked lists by freq",
     "Design an LFU cache with O(1) get and put.",
     "Two dicts: key->node, freq->DLL of nodes. On access, bump freq and move node to the next DLL. Track min_freq for eviction.",
     """class LFUCache:
    def __init__(self, capacity: int):
        pass

    def get(self, key: int) -> int:
        pass

    def put(self, key: int, value: int) -> None:
        pass


if __name__ == "__main__":
    c = LFUCache(2)
    c.put(1, 1); c.put(2, 2)
    print(c.get(1))     # expected 1  (freq of 1 now 2)
    c.put(3, 3)         # evicts 2 (lfu)
    print(c.get(2))     # expected -1
    print(c.get(3))     # expected 3
"""),
]


def slug_to_filename(num: int, slug: str) -> str:
    safe = slug.replace("-", "_")
    return f"{num:04d}_{safe}.py"


def header(num: int, slug: str, title: str, difficulty: str, pattern: str, description: str, hint: str) -> str:
    url = f"https://leetcode.com/problems/{slug}/"
    return f'''"""
LC {num}. {title}
Difficulty: {difficulty}
Pattern: {pattern}
LeetCode: {url}

{description}

Hint:
    {hint}
"""
'''


def main():
    ROOT.mkdir(parents=True, exist_ok=True)

    common = '''"""Shared helpers for linked list and tree problems."""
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
'''
    (ROOT / "_common.py").write_text(common)

    dirs = {
        "Easy":   ROOT / "01-easy",
        "Medium": ROOT / "02-medium",
        "Hard":   ROOT / "03-hard",
    }
    for d in dirs.values():
        d.mkdir(exist_ok=True)

    # Ensure _common is importable from subdirs via a small shim per subdir.
    shim = (
        "import sys, os\n"
        "sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))\n"
    )
    for d in dirs.values():
        init_py = d / "_shim.py"
        init_py.write_text(shim)

    # Create a small sitecustomize-like file: each problem file sources this so `from _common import ...` works.
    # Simpler: inject the shim at the top of every problem file that imports _common.
    counts = {"Easy": 0, "Medium": 0, "Hard": 0}
    for num, slug, title, difficulty, pattern, description, hint, body in PROBLEMS:
        folder = dirs[difficulty]
        fname = slug_to_filename(num, slug)
        head = header(num, slug, title, difficulty, pattern, description, hint)
        needs_shim = "from _common import" in body
        shim_line = (
            "import sys, os\n"
            "sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))\n"
            if needs_shim else ""
        )
        (folder / fname).write_text(head + shim_line + body)
        counts[difficulty] += 1

    # README.md
    by_diff = {"Easy": [], "Medium": [], "Hard": []}
    for num, slug, title, difficulty, pattern, _, _, _ in PROBLEMS:
        url = f"https://leetcode.com/problems/{slug}/"
        by_diff[difficulty].append((num, title, pattern, url))
    for k in by_diff:
        by_diff[k].sort()

    readme = ["# Apple LeetCode — Interview Prep",
              "",
              "Comprehensive practice set for Apple round-two coding interviews.",
              "",
              f"**{sum(counts.values())} problems** = {counts['Easy']} Easy + {counts['Medium']} Medium + {counts['Hard']} Hard.",
              "",
              "## Structure",
              "",
              "- `01-easy/` — warm-up patterns, must-know fundamentals",
              "- `02-medium/` — the interview bread and butter",
              "- `03-hard/` — the differentiators",
              "- `_common.py` — `TreeNode` and `ListNode` helpers",
              "",
              "## How to use",
              "",
              "1. Each file has: statement, pattern tag, LeetCode URL, hint, starter stub.",
              "2. Attempt the problem; run `python3 <file>` to see your output vs expected.",
              "3. If stuck for ~20 minutes, open the LeetCode link and read editorial / discuss.",
              "4. After solving, re-implement from scratch the next day. Then again after 3 days.",
              "",
              "See `STUDY-PLAN.md` for a prioritized attack order given a time crunch.",
              "",
              ]

    for diff in ("Easy", "Medium", "Hard"):
        readme.append(f"## {diff} ({counts[diff]})")
        readme.append("")
        readme.append("| # | Title | Pattern | Link |")
        readme.append("|---|-------|---------|------|")
        for num, title, pattern, url in by_diff[diff]:
            readme.append(f"| {num} | {title} | {pattern} | [LC]({url}) |")
        readme.append("")

    (ROOT / "README.md").write_text("\n".join(readme))

    # STUDY-PLAN.md — a time-crunched ordering by Apple frequency / payoff.
    plan = """# Apple Round-Two Study Plan

Short on time? Work this order. Each tier should take ~1-2 days of focused effort.

## Tier 1 — If you only have 2-3 days, do THESE (high-frequency Apple problems)

### Must-know (expect to see something like these)
1. **LC 1** Two Sum — hashmap one-pass
2. **LC 146** LRU Cache — hashmap + DLL (constantly asked)
3. **LC 42** Trapping Rain Water — two pointers
4. **LC 200** Number of Islands — DFS/BFS flood fill
5. **LC 56** Merge Intervals — sort + sweep
6. **LC 253** Meeting Rooms II — heap / sweep line
7. **LC 15** 3Sum — sort + two pointers
8. **LC 49** Group Anagrams — hashmap with canonical key
9. **LC 20** Valid Parentheses — stack
10. **LC 121** Best Time to Buy and Sell Stock — one-pass min
11. **LC 215** Kth Largest Element — heap / quickselect
12. **LC 973** K Closest Points — heap
13. **LC 206** Reverse Linked List — pointer swap
14. **LC 236** LCA of Binary Tree — DFS
15. **LC 23** Merge k Sorted Lists — min-heap

## Tier 2 — Expand your pattern coverage (days 3-5)

### Sliding window
- LC 3 Longest Substring Without Repeating Characters
- LC 76 Minimum Window Substring
- LC 239 Sliding Window Maximum

### Trees
- LC 102 Level Order Traversal
- LC 199 Right Side View
- LC 98 Validate BST
- LC 230 Kth Smallest in BST
- LC 297 Serialize/Deserialize Binary Tree

### DP
- LC 53 Maximum Subarray (Kadane)
- LC 300 Longest Increasing Subsequence
- LC 322 Coin Change
- LC 139 Word Break
- LC 91 Decode Ways
- LC 198 House Robber

### Graphs / BFS
- LC 207 Course Schedule
- LC 127 Word Ladder
- LC 994 Rotting Oranges
- LC 695 Max Area of Island

### Linked lists
- LC 21 Merge Two Sorted Lists
- LC 141 Linked List Cycle
- LC 19 Remove Nth From End
- LC 25 Reverse Nodes in k-Group

### Backtracking
- LC 17 Letter Combinations
- LC 22 Generate Parentheses
- LC 39 Combination Sum
- LC 46 Permutations
- LC 79 Word Search

### Design
- LC 155 Min Stack
- LC 208 Implement Trie
- LC 295 Find Median from Data Stream
- LC 460 LFU Cache

## Tier 3 — Breadth (days 6-7)

The rest of the easy/medium set. Do 1 cold, 1 hint-assisted, 1 editorial per sitting. Rotate topics.

## The day before the interview

- NO new problems.
- Redo 5 tier-1 problems from memory.
- Verbalize your approach out loud. The interview is as much about **communicating** as coding.
- Sleep.

## In the interview

1. **Clarify** inputs, outputs, constraints, edge cases BEFORE coding.
2. **Say the brute force**, then the optimization, then code.
3. **Walk through one example** before you write code.
4. **Narrate** as you code — invariants, time/space complexity.
5. When done, **trace a test case** and name 2-3 edge cases.
6. If stuck: say "let me try a different angle" — DON'T go silent.

Good luck.
"""
    (ROOT / "STUDY-PLAN.md").write_text(plan)

    # Cleanup: remove unused shim files (we inlined the path shim where needed).
    for d in dirs.values():
        shim_path = d / "_shim.py"
        if shim_path.exists():
            shim_path.unlink()

    print(f"wrote {sum(counts.values())} problems to {ROOT}")
    print(f"  easy: {counts['Easy']}  medium: {counts['Medium']}  hard: {counts['Hard']}")


if __name__ == "__main__":
    main()
