class Solution:

    def encode(self, strs: List[str]) -> str:
        result = ""
        for word in strs:
            result += f"{len(word)}#{word}"
        return result
    def decode(self, s: str) -> List[str]:
        # #5hello#3yes
        result,i = [],0
        while i < len(s):
            j = i
            while s[j] != "#":
                j += 1
            length = int(s[i:j])
            result.append(s[j+1:j+1+length])
            i = length + j + 1
        return result
        