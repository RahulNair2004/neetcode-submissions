class Solution:
    def isPalindrome(self, s: str) -> bool:
        n = len(s)
        s=s.lower()
        cleaned = ""
        for char in s:
            if char.isalnum():
                cleaned = char+cleaned
        return cleaned==cleaned[::-1]
          


