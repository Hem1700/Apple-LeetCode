"""
LC 9. Palindrome Number
Difficulty: Easy
Pattern: Reverse half
LeetCode: https://leetcode.com/problems/palindrome-number/

Is x a palindrome (without converting to string)?

Hint:
    Reverse the lower half and compare with the upper half. Negatives are never palindromes.
"""
def is_palindrome_num(x: int) -> bool:
    word = list(str(x))
    if word == word[::-1]:
        return True
    else:
        return False



if __name__ == "__main__":
    print(is_palindrome_num(121))   # expected True
    print(is_palindrome_num(-121))  # expected False
    print(is_palindrome_num(10))    # expected False
