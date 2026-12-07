class Solution:
    def longestPalindrome(self, s: str) -> str:
        length = 1
        res = ""
        for i in range(len(s)):
            #odd substring
            l, r = i, i
            odd = self.find_palindrome(s, l, r)
            if len(odd) > len(res):
                res = odd
            #even substring
            l, r = i, i + 1
            even = self.find_palindrome(s, l, r)
            if len(even) > len(res):
                res = even
        return res 

    def find_palindrome(self, s, l, r):
        res = ""
        while l >=0 and r <=len(s) -1 and s[l] == s[r]:
            l -= 1
            r += 1
        return s[l+1:r]
    