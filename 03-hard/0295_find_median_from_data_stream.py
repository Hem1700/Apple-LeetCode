"""
LC 295. Find Median from Data Stream
Difficulty: Hard
Pattern: Two heaps
LeetCode: https://leetcode.com/problems/find-median-from-data-stream/

Add nums; return median at any time.

Hint:
    Max-heap (lower half) and min-heap (upper half). Keep sizes within 1; median is top of larger or average of tops.
"""
class MedianFinder:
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
