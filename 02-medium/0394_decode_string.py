"""
LC 394. Decode String
Difficulty: Medium
Pattern: Stack
LeetCode: https://leetcode.com/problems/decode-string/

Decode strings like '3[a2[c]]' -> 'accaccacc'.

Hint:
    Two stacks (count and prev-string) OR one stack of (count, string). On ']' pop and build.
"""
def decode_string(s: str) -> str:
    # Your code here
    pass


if __name__ == "__main__":
    print(decode_string("3[a]2[bc]"))      # expected "aaabcbc"
    print(decode_string("3[a2[c]]"))       # expected "accaccacc"
    print(decode_string("2[abc]3[cd]ef"))  # expected "abcabccdcdcdef"
