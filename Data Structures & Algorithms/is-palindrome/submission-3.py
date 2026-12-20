class Solution:
    def isPalindrome(self, s: str) -> bool:
        new = ""
        left = 0
        for char in s:
            if char.isalnum():
                new += char
        new = new.lower()
        right = len(new)-1

        while left <= right and new[left]==new[right]:
            left += 1
            right -= 1

        if left <= right:
            return False
        return True