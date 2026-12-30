"""
LC 155. Min Stack
Difficulty: Easy
Pattern: Stack with running min
LeetCode: https://leetcode.com/problems/min-stack/

Design a stack supporting push, pop, top, and get_min — all in O(1).

Hint:
    Store pairs (val, current_min) on the stack, OR use a second stack of mins that only grows on new minima.
"""
class MinStack:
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
