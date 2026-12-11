class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        #use hashmap to track number of character occurences
        cnt = {}
        i, j = 0, 0 
        res = 0 
        while j < len(s):
            cnt[s[j]] = cnt.get(s[j], 0) + 1 
            while cnt[s[j]] > 1:
                cnt[s[i]] -= 1
                i += 1
            res = max(j - i +1, res)
            j += 1
        return res