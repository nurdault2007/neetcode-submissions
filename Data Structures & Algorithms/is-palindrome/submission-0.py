class Solution:
    def isPalindrome(self, s: str) -> bool:
        l = []
        ns = s.lower()
        for c in ns:
            if c.isalnum():
                l.append(c)
        if l == l[::-1]:
            return True
        else:
            return False

        