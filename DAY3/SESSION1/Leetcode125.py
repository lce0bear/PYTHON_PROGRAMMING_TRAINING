class Solution:
    def isPalindrome(self, s: str) -> bool:
        new=""
        for i in range(len(s)):
            if s[i].isupper():
                new+=s[i].lower()
            elif s[i].isspace():
                continue
            elif not s[i].isalnum():
                continue
            else:
                new+=s[i]        
        if new==new[::-1]:
            return True
        else:
            return False