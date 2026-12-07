class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        dic = {}
        for word in strs:
            sort = "".join(sorted(word))
            if sort in dic:
                dic[sort].append(word)
            else:
                dic[sort] = [word]
        return list(dic.values())