class Solution:

    def encode(self, strs: List[str]) -> str:
        news = ""
        for string in strs:
            news += str(len(string)) + "-" + string
        return news
    def decode(self, s: str) -> List[str]:
        newl = []
        i = 0
        while i < len(s):
            j = i
            while s[j] != '-':
                j+=1
            length = int(s[i:j])
            newl.append(s[j+1:j+1+length])
            i = j+1+length
        return newl