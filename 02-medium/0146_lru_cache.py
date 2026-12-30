"""
LC 146. LRU Cache
Difficulty: Medium
Pattern: Hashmap + doubly linked list
LeetCode: https://leetcode.com/problems/lru-cache/

Design an LRU cache with O(1) get and put.

Hint:
    Dict maps key -> node; doubly linked list holds recency order. Move-to-front on access.
"""
class LRUCache:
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
