"""
LC 383. Ransom Note
Difficulty: Easy
Pattern: Counter
LeetCode: https://leetcode.com/problems/ransom-note/

Can ransomNote be built from the letters in magazine?

Hint:
    Counter(magazine) >= Counter(ransomNote) (elementwise).
"""
def can_construct(ransom_note: str, magazine: str) -> bool:
    # Your code here
    pass


if __name__ == "__main__":
    print(can_construct("a", "b"))       # expected False
    print(can_construct("aa", "aab"))    # expected True
