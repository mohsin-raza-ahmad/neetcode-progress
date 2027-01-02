class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        charset = set()
        if len(s) == 0:
            return 0
        if len(s) == 1:
            return 1
        l = 0
        r = 0
        longest = 0
        while r < len(s):
            while s[r] in charset: 
                charset.remove(s[l])
                l+=1
            charset.add(s[r])
            longest = max(longest, r-l+1)
            r+=1
        return longest
