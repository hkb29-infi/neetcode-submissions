class Solution:
    def isPalindrome(self, s: str) -> bool:
        new = ""

        for char in s:
            if char.isalnum():
                new += char
        new = new.lower()
        return new==new[::-1]