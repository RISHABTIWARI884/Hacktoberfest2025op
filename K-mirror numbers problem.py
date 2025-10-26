from typing import List

class Solution:
    def createPalindrome(self, num: int, odd: bool) -> int:
        """Create a decimal palindrome from num."""
        x = num
        if odd:
            x //= 10
        result = num
        while x > 0:
            result = result * 10 + x % 10
            x //= 10
        return result

    def isPalindrome(self, num: int, base: int) -> bool:
        """Check if num is a palindrome in given base."""
        digits = []
        temp = num
        while temp > 0:
            digits.append(temp % base)
            temp //= base
        return digits == digits[::-1]

    def kMirror(self, k: int, n: int) -> int:
        """Return sum of first n numbers that are palindromes in base 10 and base k."""
        total = 0
        count = 0
        length = 1
        
        while count < n:
            for i in range(10 ** (length - 1), 10 ** length):
                if count >= n:
                    break
                # Odd-length palindrome
                p = self.createPalindrome(i, True)
                if self.isPalindrome(p, k):
                    total += p
                    count += 1
                if count >= n:
                    break
                # Even-length palindrome
                p = self.createPalindrome(i, False)
                if self.isPalindrome(p, k):
                    total += p
                    count += 1
            length += 1
        
        return total
