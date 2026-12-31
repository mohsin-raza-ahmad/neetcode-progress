class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        charmap = {}
        l = 0
        r = 0
        maxf = 0
        res = 0
        while r < len(s):
            charmap[s[r]] = 1 + charmap.get(s[r], 0)
            maxf = max(maxf, charmap[s[r]])
            while (r-l+1) - maxf > k:
                charmap[s[l]] -= 1
                l+=1
            res = max(r-l+1, res)
            r+=1
        return res