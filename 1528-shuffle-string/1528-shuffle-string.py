class Solution:
    def restoreString(self, s: str, indices: list[int]) -> str:
        s = list(map(lambda x:x,s))
        result = list(" "*len(s))
        for i in range(len(indices)):
            result[indices[i]]=s[i]
        return "".join(result)