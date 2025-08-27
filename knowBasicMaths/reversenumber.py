# 7. Reverse Integer
# Solved
# Medium
# Topics
# premium lock icon
# Companies
# Given a signed 32-bit integer x, return x with its digits reversed. If reversing x causes the value to go outside the signed 32-bit integer range [-231, 231 - 1], then return 0.

# Assume the environment does not allow you to store 64-bit integers (signed or unsigned).

 

# Example 1:

# Input: x = 123
# Output: 321
# Example 2:

# Input: x = -123
# Output: -321
# Example 3:

# Input: x = 120
# Output: 21
 

# Constraints:

# -231 <= x <= 231 - 1

class Solution:
    def reverse(self, x: int) -> int:
        sign = -1 if x < 0 else 1
        a = str(abs(x))
        b = list(a)        # convert string to list of chars
        b.reverse()        # reverse in place
        rev = int("".join(b)) * sign

        # handle 32-bit signed integer overflow
        if rev < -2**31 or rev > 2**31 - 1:
            return 0
        return rev
