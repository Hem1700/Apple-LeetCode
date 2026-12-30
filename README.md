# Apple LeetCode — Interview Prep

Comprehensive practice set for Apple round-two coding interviews.

**212 problems** = 57 Easy + 116 Medium + 39 Hard.

## Structure

- `01-easy/` — warm-up patterns, must-know fundamentals
- `02-medium/` — the interview bread and butter
- `03-hard/` — the differentiators
- `_common.py` — `TreeNode` and `ListNode` helpers

## How to use

1. Each file has: statement, pattern tag, LeetCode URL, hint, starter stub.
2. Attempt the problem; run `python3 <file>` to see your output vs expected.
3. If stuck for ~20 minutes, open the LeetCode link and read editorial / discuss.
4. After solving, re-implement from scratch the next day. Then again after 3 days.

See `STUDY-PLAN.md` for a prioritized attack order given a time crunch.

## Easy (57)

| # | Title | Pattern | Link |
|---|-------|---------|------|
| 1 | Two Sum | Hashmap one-pass | [LC](https://leetcode.com/problems/two-sum/) |
| 7 | Reverse Integer | Math + overflow check | [LC](https://leetcode.com/problems/reverse-integer/) |
| 9 | Palindrome Number | Reverse half | [LC](https://leetcode.com/problems/palindrome-number/) |
| 13 | Roman to Integer | Lookup + peek-ahead | [LC](https://leetcode.com/problems/roman-to-integer/) |
| 14 | Longest Common Prefix | Vertical scan | [LC](https://leetcode.com/problems/longest-common-prefix/) |
| 20 | Valid Parentheses | Stack | [LC](https://leetcode.com/problems/valid-parentheses/) |
| 21 | Merge Two Sorted Lists | Two pointers on linked lists | [LC](https://leetcode.com/problems/merge-two-sorted-lists/) |
| 26 | Remove Duplicates from Sorted Array | Read/write two pointers | [LC](https://leetcode.com/problems/remove-duplicates-from-sorted-array/) |
| 27 | Remove Element | Read/write two pointers | [LC](https://leetcode.com/problems/remove-element/) |
| 35 | Search Insert Position | Binary search (leftmost) | [LC](https://leetcode.com/problems/search-insert-position/) |
| 66 | Plus One | Digit arithmetic with carry | [LC](https://leetcode.com/problems/plus-one/) |
| 69 | Sqrt(x) | Binary search | [LC](https://leetcode.com/problems/sqrtx/) |
| 70 | Climbing Stairs | DP / Fibonacci | [LC](https://leetcode.com/problems/climbing-stairs/) |
| 88 | Merge Sorted Array | Two pointers, fill from back | [LC](https://leetcode.com/problems/merge-sorted-array/) |
| 94 | Binary Tree Inorder Traversal | Recursion / stack | [LC](https://leetcode.com/problems/binary-tree-inorder-traversal/) |
| 100 | Same Tree | Recursion | [LC](https://leetcode.com/problems/same-tree/) |
| 101 | Symmetric Tree | Mirror recursion | [LC](https://leetcode.com/problems/symmetric-tree/) |
| 104 | Maximum Depth of Binary Tree | DFS recursion | [LC](https://leetcode.com/problems/maximum-depth-of-binary-tree/) |
| 108 | Convert Sorted Array to BST | Divide and conquer | [LC](https://leetcode.com/problems/convert-sorted-array-to-binary-search-tree/) |
| 110 | Balanced Binary Tree | Post-order DFS | [LC](https://leetcode.com/problems/balanced-binary-tree/) |
| 112 | Path Sum | DFS | [LC](https://leetcode.com/problems/path-sum/) |
| 118 | Pascal's Triangle | Row-by-row DP | [LC](https://leetcode.com/problems/pascals-triangle/) |
| 121 | Best Time to Buy and Sell Stock | One-pass min tracking | [LC](https://leetcode.com/problems/best-time-to-buy-and-sell-stock/) |
| 125 | Valid Palindrome | Two pointers + alnum skip | [LC](https://leetcode.com/problems/valid-palindrome/) |
| 136 | Single Number | XOR cancellation | [LC](https://leetcode.com/problems/single-number/) |
| 141 | Linked List Cycle | Floyd's tortoise and hare | [LC](https://leetcode.com/problems/linked-list-cycle/) |
| 155 | Min Stack | Stack with running min | [LC](https://leetcode.com/problems/min-stack/) |
| 160 | Intersection of Two Linked Lists | Two pointers, swap heads | [LC](https://leetcode.com/problems/intersection-of-two-linked-lists/) |
| 169 | Majority Element | Boyer-Moore voting | [LC](https://leetcode.com/problems/majority-element/) |
| 191 | Number of 1 Bits | Bit manipulation | [LC](https://leetcode.com/problems/number-of-1-bits/) |
| 198 | House Robber | DP | [LC](https://leetcode.com/problems/house-robber/) |
| 202 | Happy Number | Cycle detection on int sequence | [LC](https://leetcode.com/problems/happy-number/) |
| 205 | Isomorphic Strings | Two hashmaps | [LC](https://leetcode.com/problems/isomorphic-strings/) |
| 206 | Reverse Linked List | Iterative pointer reversal | [LC](https://leetcode.com/problems/reverse-linked-list/) |
| 217 | Contains Duplicate | Hashset | [LC](https://leetcode.com/problems/contains-duplicate/) |
| 226 | Invert Binary Tree | Recursion | [LC](https://leetcode.com/problems/invert-binary-tree/) |
| 232 | Implement Queue using Stacks | Two stacks | [LC](https://leetcode.com/problems/implement-queue-using-stacks/) |
| 234 | Palindrome Linked List | Find middle + reverse second half | [LC](https://leetcode.com/problems/palindrome-linked-list/) |
| 242 | Valid Anagram | Counter | [LC](https://leetcode.com/problems/valid-anagram/) |
| 263 | Ugly Number | Factor out 2/3/5 | [LC](https://leetcode.com/problems/ugly-number/) |
| 268 | Missing Number | Sum formula / XOR | [LC](https://leetcode.com/problems/missing-number/) |
| 278 | First Bad Version | Binary search (leftmost) | [LC](https://leetcode.com/problems/first-bad-version/) |
| 283 | Move Zeroes | Read/write two pointers | [LC](https://leetcode.com/problems/move-zeroes/) |
| 344 | Reverse String | Two pointers in place | [LC](https://leetcode.com/problems/reverse-string/) |
| 383 | Ransom Note | Counter | [LC](https://leetcode.com/problems/ransom-note/) |
| 387 | First Unique Character in a String | Counter | [LC](https://leetcode.com/problems/first-unique-character-in-a-string/) |
| 412 | Fizz Buzz | Modulo | [LC](https://leetcode.com/problems/fizz-buzz/) |
| 448 | Find All Numbers Disappeared in an Array | Index marking | [LC](https://leetcode.com/problems/find-all-numbers-disappeared-in-an-array/) |
| 509 | Fibonacci Number | DP / rolling pair | [LC](https://leetcode.com/problems/fibonacci-number/) |
| 543 | Diameter of Binary Tree | DFS with side-effect | [LC](https://leetcode.com/problems/diameter-of-binary-tree/) |
| 572 | Subtree of Another Tree | Recursion / same-tree | [LC](https://leetcode.com/problems/subtree-of-another-tree/) |
| 617 | Merge Two Binary Trees | Recursion | [LC](https://leetcode.com/problems/merge-two-binary-trees/) |
| 680 | Valid Palindrome II | Two pointers with one skip | [LC](https://leetcode.com/problems/valid-palindrome-ii/) |
| 704 | Binary Search | Classic binary search | [LC](https://leetcode.com/problems/binary-search/) |
| 844 | Backspace String Compare | Stack or two-pointer from back | [LC](https://leetcode.com/problems/backspace-string-compare/) |
| 876 | Middle of the Linked List | Slow/fast pointers | [LC](https://leetcode.com/problems/middle-of-the-linked-list/) |
| 1046 | Last Stone Weight | Max-heap simulation | [LC](https://leetcode.com/problems/last-stone-weight/) |

## Medium (116)

| # | Title | Pattern | Link |
|---|-------|---------|------|
| 2 | Add Two Numbers | Linked-list digit arithmetic | [LC](https://leetcode.com/problems/add-two-numbers/) |
| 3 | Longest Substring Without Repeating Characters | Sliding window + hashmap | [LC](https://leetcode.com/problems/longest-substring-without-repeating-characters/) |
| 5 | Longest Palindromic Substring | Expand around center | [LC](https://leetcode.com/problems/longest-palindromic-substring/) |
| 8 | String to Integer (atoi) | Stateful parse | [LC](https://leetcode.com/problems/string-to-integer-atoi/) |
| 11 | Container With Most Water | Two pointers | [LC](https://leetcode.com/problems/container-with-most-water/) |
| 15 | 3Sum | Sort + two pointers | [LC](https://leetcode.com/problems/3sum/) |
| 16 | 3Sum Closest | Sort + two pointers | [LC](https://leetcode.com/problems/3sum-closest/) |
| 17 | Letter Combinations of a Phone Number | Backtracking | [LC](https://leetcode.com/problems/letter-combinations-of-a-phone-number/) |
| 19 | Remove Nth Node From End of List | Two pointers with gap | [LC](https://leetcode.com/problems/remove-nth-node-from-end-of-list/) |
| 22 | Generate Parentheses | Backtracking | [LC](https://leetcode.com/problems/generate-parentheses/) |
| 24 | Swap Nodes in Pairs | Linked list rewire | [LC](https://leetcode.com/problems/swap-nodes-in-pairs/) |
| 31 | Next Permutation | In-place lexicographic step | [LC](https://leetcode.com/problems/next-permutation/) |
| 33 | Search in Rotated Sorted Array | Modified binary search | [LC](https://leetcode.com/problems/search-in-rotated-sorted-array/) |
| 34 | Find First and Last Position | Boundary binary search | [LC](https://leetcode.com/problems/find-first-and-last-position-of-element-in-sorted-array/) |
| 36 | Valid Sudoku | Hashsets per row/col/box | [LC](https://leetcode.com/problems/valid-sudoku/) |
| 39 | Combination Sum | Backtracking | [LC](https://leetcode.com/problems/combination-sum/) |
| 43 | Multiply Strings | Elementary multiplication | [LC](https://leetcode.com/problems/multiply-strings/) |
| 45 | Jump Game II | Greedy BFS-like | [LC](https://leetcode.com/problems/jump-game-ii/) |
| 46 | Permutations | Backtracking | [LC](https://leetcode.com/problems/permutations/) |
| 47 | Permutations II | Backtracking + dedupe | [LC](https://leetcode.com/problems/permutations-ii/) |
| 48 | Rotate Image | Transpose + reverse | [LC](https://leetcode.com/problems/rotate-image/) |
| 49 | Group Anagrams | Hashmap with canonical key | [LC](https://leetcode.com/problems/group-anagrams/) |
| 50 | Pow(x, n) | Fast exponentiation | [LC](https://leetcode.com/problems/powx-n/) |
| 53 | Maximum Subarray | Kadane's | [LC](https://leetcode.com/problems/maximum-subarray/) |
| 54 | Spiral Matrix | Layer-by-layer | [LC](https://leetcode.com/problems/spiral-matrix/) |
| 55 | Jump Game | Greedy | [LC](https://leetcode.com/problems/jump-game/) |
| 56 | Merge Intervals | Sort by start | [LC](https://leetcode.com/problems/merge-intervals/) |
| 57 | Insert Interval | Sweep | [LC](https://leetcode.com/problems/insert-interval/) |
| 59 | Spiral Matrix II | Layer-by-layer build | [LC](https://leetcode.com/problems/spiral-matrix-ii/) |
| 61 | Rotate List | Find-tail + rewire | [LC](https://leetcode.com/problems/rotate-list/) |
| 62 | Unique Paths | DP (combinatorics) | [LC](https://leetcode.com/problems/unique-paths/) |
| 64 | Minimum Path Sum | DP | [LC](https://leetcode.com/problems/minimum-path-sum/) |
| 71 | Simplify Path | Stack | [LC](https://leetcode.com/problems/simplify-path/) |
| 73 | Set Matrix Zeroes | Use first row/col as markers | [LC](https://leetcode.com/problems/set-matrix-zeroes/) |
| 74 | Search a 2D Matrix | Treat as 1D sorted | [LC](https://leetcode.com/problems/search-a-2d-matrix/) |
| 75 | Sort Colors | Dutch national flag (3-way) | [LC](https://leetcode.com/problems/sort-colors/) |
| 78 | Subsets | Backtracking / bitmask | [LC](https://leetcode.com/problems/subsets/) |
| 79 | Word Search | DFS + backtracking on grid | [LC](https://leetcode.com/problems/word-search/) |
| 90 | Subsets II | Backtracking + dedupe | [LC](https://leetcode.com/problems/subsets-ii/) |
| 91 | Decode Ways | DP | [LC](https://leetcode.com/problems/decode-ways/) |
| 92 | Reverse Linked List II | Segment reversal | [LC](https://leetcode.com/problems/reverse-linked-list-ii/) |
| 98 | Validate Binary Search Tree | DFS with bounds | [LC](https://leetcode.com/problems/validate-binary-search-tree/) |
| 102 | Binary Tree Level Order Traversal | BFS | [LC](https://leetcode.com/problems/binary-tree-level-order-traversal/) |
| 103 | Binary Tree Zigzag Level Order Traversal | BFS with flip | [LC](https://leetcode.com/problems/binary-tree-zigzag-level-order-traversal/) |
| 105 | Construct Binary Tree from Preorder/Inorder | Recursion + hashmap | [LC](https://leetcode.com/problems/construct-binary-tree-from-preorder-and-inorder-traversal/) |
| 114 | Flatten Binary Tree to Linked List | Reverse preorder DFS | [LC](https://leetcode.com/problems/flatten-binary-tree-to-linked-list/) |
| 116 | Populating Next Right Pointers | Level pointers | [LC](https://leetcode.com/problems/populating-next-right-pointers-in-each-node/) |
| 128 | Longest Consecutive Sequence | Hashset + skip starts | [LC](https://leetcode.com/problems/longest-consecutive-sequence/) |
| 129 | Sum Root to Leaf Numbers | DFS accumulator | [LC](https://leetcode.com/problems/sum-root-to-leaf-numbers/) |
| 130 | Surrounded Regions | Border DFS + flip | [LC](https://leetcode.com/problems/surrounded-regions/) |
| 131 | Palindrome Partitioning | Backtracking | [LC](https://leetcode.com/problems/palindrome-partitioning/) |
| 133 | Clone Graph | DFS/BFS with map | [LC](https://leetcode.com/problems/clone-graph/) |
| 134 | Gas Station | Greedy | [LC](https://leetcode.com/problems/gas-station/) |
| 138 | Copy List with Random Pointer | Hashmap or weave-unweave | [LC](https://leetcode.com/problems/copy-list-with-random-pointer/) |
| 139 | Word Break | DP | [LC](https://leetcode.com/problems/word-break/) |
| 142 | Linked List Cycle II | Floyd's with cycle start | [LC](https://leetcode.com/problems/linked-list-cycle-ii/) |
| 143 | Reorder List | Mid + reverse + merge | [LC](https://leetcode.com/problems/reorder-list/) |
| 146 | LRU Cache | Hashmap + doubly linked list | [LC](https://leetcode.com/problems/lru-cache/) |
| 148 | Sort List | Merge sort on linked list | [LC](https://leetcode.com/problems/sort-list/) |
| 150 | Evaluate Reverse Polish Notation | Stack | [LC](https://leetcode.com/problems/evaluate-reverse-polish-notation/) |
| 151 | Reverse Words in a String | Split/strip or in-place | [LC](https://leetcode.com/problems/reverse-words-in-a-string/) |
| 152 | Maximum Product Subarray | Track min and max | [LC](https://leetcode.com/problems/maximum-product-subarray/) |
| 153 | Find Minimum in Rotated Sorted Array | Binary search | [LC](https://leetcode.com/problems/find-minimum-in-rotated-sorted-array/) |
| 162 | Find Peak Element | Binary search | [LC](https://leetcode.com/problems/find-peak-element/) |
| 189 | Rotate Array | Three reversals | [LC](https://leetcode.com/problems/rotate-array/) |
| 199 | Binary Tree Right Side View | BFS last per level | [LC](https://leetcode.com/problems/binary-tree-right-side-view/) |
| 200 | Number of Islands | DFS/BFS on grid | [LC](https://leetcode.com/problems/number-of-islands/) |
| 207 | Course Schedule | Topological sort / cycle detection | [LC](https://leetcode.com/problems/course-schedule/) |
| 208 | Implement Trie | Trie | [LC](https://leetcode.com/problems/implement-trie-prefix-tree/) |
| 209 | Minimum Size Subarray Sum | Sliding window | [LC](https://leetcode.com/problems/minimum-size-subarray-sum/) |
| 210 | Course Schedule II | Topological sort | [LC](https://leetcode.com/problems/course-schedule-ii/) |
| 215 | Kth Largest Element in an Array | Heap or quickselect | [LC](https://leetcode.com/problems/kth-largest-element-in-an-array/) |
| 221 | Maximal Square | DP | [LC](https://leetcode.com/problems/maximal-square/) |
| 227 | Basic Calculator II | Stack | [LC](https://leetcode.com/problems/basic-calculator-ii/) |
| 230 | Kth Smallest Element in a BST | Inorder traversal | [LC](https://leetcode.com/problems/kth-smallest-element-in-a-bst/) |
| 236 | Lowest Common Ancestor of Binary Tree | DFS recursion | [LC](https://leetcode.com/problems/lowest-common-ancestor-of-a-binary-tree/) |
| 238 | Product of Array Except Self | Prefix + suffix pass | [LC](https://leetcode.com/problems/product-of-array-except-self/) |
| 240 | Search a 2D Matrix II | Staircase search | [LC](https://leetcode.com/problems/search-a-2d-matrix-ii/) |
| 253 | Meeting Rooms II | Heap / sweep line | [LC](https://leetcode.com/problems/meeting-rooms-ii/) |
| 279 | Perfect Squares | DP | [LC](https://leetcode.com/problems/perfect-squares/) |
| 287 | Find the Duplicate Number | Floyd's on index chain | [LC](https://leetcode.com/problems/find-the-duplicate-number/) |
| 289 | Game of Life | In-place encoding | [LC](https://leetcode.com/problems/game-of-life/) |
| 300 | Longest Increasing Subsequence | Patience sort / binary search | [LC](https://leetcode.com/problems/longest-increasing-subsequence/) |
| 309 | Buy/Sell Stock with Cooldown | State DP | [LC](https://leetcode.com/problems/best-time-to-buy-and-sell-stock-with-cooldown/) |
| 322 | Coin Change | Unbounded knapsack DP | [LC](https://leetcode.com/problems/coin-change/) |
| 328 | Odd Even Linked List | Pointer rewire | [LC](https://leetcode.com/problems/odd-even-linked-list/) |
| 334 | Increasing Triplet Subsequence | Two rolling bounds | [LC](https://leetcode.com/problems/increasing-triplet-subsequence/) |
| 341 | Flatten Nested List Iterator | Stack of iterators | [LC](https://leetcode.com/problems/flatten-nested-list-iterator/) |
| 347 | Top K Frequent Elements | Heap / bucket sort | [LC](https://leetcode.com/problems/top-k-frequent-elements/) |
| 380 | Insert Delete GetRandom O(1) | Array + dict swap-trick | [LC](https://leetcode.com/problems/insert-delete-getrandom-o1/) |
| 394 | Decode String | Stack | [LC](https://leetcode.com/problems/decode-string/) |
| 416 | Partition Equal Subset Sum | 0/1 knapsack DP | [LC](https://leetcode.com/problems/partition-equal-subset-sum/) |
| 417 | Pacific Atlantic Water Flow | DFS from borders | [LC](https://leetcode.com/problems/pacific-atlantic-water-flow/) |
| 424 | Longest Repeating Character Replacement | Sliding window | [LC](https://leetcode.com/problems/longest-repeating-character-replacement/) |
| 438 | Find All Anagrams in a String | Sliding window counter | [LC](https://leetcode.com/problems/find-all-anagrams-in-a-string/) |
| 442 | Find All Duplicates in an Array | Index marking | [LC](https://leetcode.com/problems/find-all-duplicates-in-an-array/) |
| 450 | Delete Node in a BST | Recursive BST ops | [LC](https://leetcode.com/problems/delete-node-in-a-bst/) |
| 452 | Min Arrows to Burst Balloons | Greedy on end | [LC](https://leetcode.com/problems/minimum-number-of-arrows-to-burst-balloons/) |
| 494 | Target Sum | DP (subset sum) | [LC](https://leetcode.com/problems/target-sum/) |
| 540 | Single Element in a Sorted Array | Binary search on pairs | [LC](https://leetcode.com/problems/single-element-in-a-sorted-array/) |
| 542 | 01 Matrix | Multi-source BFS | [LC](https://leetcode.com/problems/01-matrix/) |
| 547 | Number of Provinces | Union-find / DFS | [LC](https://leetcode.com/problems/number-of-provinces/) |
| 560 | Subarray Sum Equals K | Prefix sum + hashmap | [LC](https://leetcode.com/problems/subarray-sum-equals-k/) |
| 567 | Permutation in String | Sliding window counter | [LC](https://leetcode.com/problems/permutation-in-string/) |
| 621 | Task Scheduler | Greedy / math | [LC](https://leetcode.com/problems/task-scheduler/) |
| 647 | Palindromic Substrings | Expand around center | [LC](https://leetcode.com/problems/palindromic-substrings/) |
| 692 | Top K Frequent Words | Heap with custom compare | [LC](https://leetcode.com/problems/top-k-frequent-words/) |
| 695 | Max Area of Island | DFS/BFS | [LC](https://leetcode.com/problems/max-area-of-island/) |
| 735 | Asteroid Collision | Stack | [LC](https://leetcode.com/problems/asteroid-collision/) |
| 739 | Daily Temperatures | Monotonic stack | [LC](https://leetcode.com/problems/daily-temperatures/) |
| 875 | Koko Eating Bananas | Binary search on the answer | [LC](https://leetcode.com/problems/koko-eating-bananas/) |
| 973 | K Closest Points to Origin | Max-heap / quickselect | [LC](https://leetcode.com/problems/k-closest-points-to-origin/) |
| 994 | Rotting Oranges | Multi-source BFS | [LC](https://leetcode.com/problems/rotting-oranges/) |
| 1091 | Shortest Path in Binary Matrix | BFS 8-directional | [LC](https://leetcode.com/problems/shortest-path-in-binary-matrix/) |
| 1143 | Longest Common Subsequence | DP | [LC](https://leetcode.com/problems/longest-common-subsequence/) |
| 1249 | Min Remove to Make Valid Parentheses | Stack or two-pass | [LC](https://leetcode.com/problems/minimum-remove-to-make-valid-parentheses/) |

## Hard (39)

| # | Title | Pattern | Link |
|---|-------|---------|------|
| 4 | Median of Two Sorted Arrays | Binary search on partition | [LC](https://leetcode.com/problems/median-of-two-sorted-arrays/) |
| 10 | Regular Expression Matching | DP | [LC](https://leetcode.com/problems/regular-expression-matching/) |
| 23 | Merge k Sorted Lists | Min-heap or divide and conquer | [LC](https://leetcode.com/problems/merge-k-sorted-lists/) |
| 25 | Reverse Nodes in k-Group | Linked-list segment reversal | [LC](https://leetcode.com/problems/reverse-nodes-in-k-group/) |
| 32 | Longest Valid Parentheses | Stack of indices / DP | [LC](https://leetcode.com/problems/longest-valid-parentheses/) |
| 37 | Sudoku Solver | Backtracking | [LC](https://leetcode.com/problems/sudoku-solver/) |
| 41 | First Missing Positive | Cyclic sort / index as hash | [LC](https://leetcode.com/problems/first-missing-positive/) |
| 42 | Trapping Rain Water | Two pointers with running max | [LC](https://leetcode.com/problems/trapping-rain-water/) |
| 68 | Text Justification | Greedy packing | [LC](https://leetcode.com/problems/text-justification/) |
| 72 | Edit Distance | DP | [LC](https://leetcode.com/problems/edit-distance/) |
| 76 | Minimum Window Substring | Sliding window | [LC](https://leetcode.com/problems/minimum-window-substring/) |
| 84 | Largest Rectangle in Histogram | Monotonic stack | [LC](https://leetcode.com/problems/largest-rectangle-in-histogram/) |
| 124 | Binary Tree Maximum Path Sum | DFS with side-effect | [LC](https://leetcode.com/problems/binary-tree-maximum-path-sum/) |
| 127 | Word Ladder | BFS | [LC](https://leetcode.com/problems/word-ladder/) |
| 164 | Maximum Gap | Bucket sort | [LC](https://leetcode.com/problems/maximum-gap/) |
| 174 | Dungeon Game | Reverse DP | [LC](https://leetcode.com/problems/dungeon-game/) |
| 212 | Word Search II | Trie + DFS | [LC](https://leetcode.com/problems/word-search-ii/) |
| 218 | The Skyline Problem | Sweep line + heap | [LC](https://leetcode.com/problems/the-skyline-problem/) |
| 224 | Basic Calculator | Stack for parens | [LC](https://leetcode.com/problems/basic-calculator/) |
| 239 | Sliding Window Maximum | Monotonic deque | [LC](https://leetcode.com/problems/sliding-window-maximum/) |
| 269 | Alien Dictionary | Topological sort on char graph | [LC](https://leetcode.com/problems/alien-dictionary/) |
| 273 | Integer to English Words | Chunking | [LC](https://leetcode.com/problems/integer-to-english-words/) |
| 295 | Find Median from Data Stream | Two heaps | [LC](https://leetcode.com/problems/find-median-from-data-stream/) |
| 297 | Serialize and Deserialize Binary Tree | Preorder with nulls | [LC](https://leetcode.com/problems/serialize-and-deserialize-binary-tree/) |
| 301 | Remove Invalid Parentheses | BFS | [LC](https://leetcode.com/problems/remove-invalid-parentheses/) |
| 312 | Burst Balloons | Interval DP | [LC](https://leetcode.com/problems/burst-balloons/) |
| 315 | Count of Smaller Numbers After Self | Merge sort / BIT | [LC](https://leetcode.com/problems/count-of-smaller-numbers-after-self/) |
| 329 | Longest Increasing Path in a Matrix | DFS + memo | [LC](https://leetcode.com/problems/longest-increasing-path-in-a-matrix/) |
| 354 | Russian Doll Envelopes | 2D sort + LIS | [LC](https://leetcode.com/problems/russian-doll-envelopes/) |
| 378 | Kth Smallest in Sorted Matrix | Binary search on value | [LC](https://leetcode.com/problems/kth-smallest-element-in-a-sorted-matrix/) |
| 410 | Split Array Largest Sum | Binary search on the answer | [LC](https://leetcode.com/problems/split-array-largest-sum/) |
| 460 | LFU Cache | Hashmap of doubly-linked lists by freq | [LC](https://leetcode.com/problems/lfu-cache/) |
| 472 | Concatenated Words | Trie + DFS, or word-break DP | [LC](https://leetcode.com/problems/concatenated-words/) |
| 493 | Reverse Pairs | Merge sort with count | [LC](https://leetcode.com/problems/reverse-pairs/) |
| 630 | Course Schedule III | Greedy + max-heap | [LC](https://leetcode.com/problems/course-schedule-iii/) |
| 632 | Smallest Range Covering K Lists | Min-heap sliding frontier | [LC](https://leetcode.com/problems/smallest-range-covering-elements-from-k-lists/) |
| 689 | Max Sum 3 Non-Overlapping Subarrays | Prefix + left/right best | [LC](https://leetcode.com/problems/maximum-sum-of-3-non-overlapping-subarrays/) |
| 862 | Shortest Subarray with Sum at Least K | Monotonic deque on prefix | [LC](https://leetcode.com/problems/shortest-subarray-with-sum-at-least-k/) |
| 968 | Binary Tree Cameras | Greedy DFS states | [LC](https://leetcode.com/problems/binary-tree-cameras/) |
