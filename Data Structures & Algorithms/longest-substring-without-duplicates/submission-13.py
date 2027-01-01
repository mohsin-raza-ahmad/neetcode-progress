class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        charset = set()
        if len(s) == 0:
            return 0
        if len(s) == 1:
            return 1
        longest = 0
        l = 0
        r = 0
        while r < len(s):
            while s[r] in charset:
                charset.remove(s[l])
                l+=1
            longest = max(longest, r-l+1)
            charset.add(s[r])
            r+=1
        return longest
        