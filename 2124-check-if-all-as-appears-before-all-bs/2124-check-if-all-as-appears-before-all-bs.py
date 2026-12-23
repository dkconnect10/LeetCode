class Solution:
    def checkString(self, s):
        for i in range(len(s)-1,-1,-1):
            if s[i]=="a":
                if "b" in s[:i]:
                    return False
        return True    