class Solution:

    def encode(self, strs: List[str]) -> str:
        new_s = ""
        for string in strs:
            new_s += str(len(string)) + "-" + string
        return new_s

    def decode(self, s: str) -> List[str]:
        new_l = []
        i = 0
        while i < len(s):
            j = i
            while s[j] != '-':
                j+=1
            length = int(s[i:j])
            new_l.append(s[j+1: j+1+length])
            i = j+1+length
        return new_l
