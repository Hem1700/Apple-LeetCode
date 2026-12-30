"""
LC 232. Implement Queue using Stacks
Difficulty: Easy
Pattern: Two stacks
LeetCode: https://leetcode.com/problems/implement-queue-using-stacks/

Implement push/pop/peek/empty with two stacks.

Hint:
    One in-stack, one out-stack. Pour in -> out only when out is empty.
"""
class MyQueue:
    def __init__(self):
        pass

    def push(self, x: int) -> None:
        pass

    def pop(self) -> int:
        pass

    def peek(self) -> int:
        pass

    def empty(self) -> bool:
        pass


if __name__ == "__main__":
    q = MyQueue()
    q.push(1); q.push(2)
    print(q.peek())   # expected 1
    print(q.pop())    # expected 1
    print(q.empty())  # expected False
