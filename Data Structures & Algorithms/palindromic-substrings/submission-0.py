class Solution:
    def countSubstrings(self, s: str) -> int:
        res = 0
        for i in range(len(s)):
            #odd 
            l ,r = i, i
            res += self.cnt_palindrome(s, l ,r)

            #even 
            l, r = i, i +1
            res += self.cnt_palindrome(s, l, r)
        return res
    
    def cnt_palindrome(self, s, l ,r):
        palindromes = 0
        while l >=0 and r <= len(s) - 1 and s[l] == s[r]:
            palindromes += 1
            l -= 1
            r += 1
        return palindromes