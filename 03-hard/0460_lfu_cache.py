"""
LC 460. LFU Cache
Difficulty: Hard
Pattern: Hashmap of doubly-linked lists by freq
LeetCode: https://leetcode.com/problems/lfu-cache/

Design an LFU cache with O(1) get and put.

Hint:
    Two dicts: key->node, freq->DLL of nodes. On access, bump freq and move node to the next DLL. Track min_freq for eviction.
"""
class LFUCache:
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
