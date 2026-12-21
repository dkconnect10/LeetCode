class Solution:
    def secondHighest(self, s: str) -> int:
        digit = []

        for i in s:
            if i.isdigit() and i not in digit:
                digit.append(i)
        digit.sort()
        print(digit)
        if len(digit)>1:
            return int(digit[-2])
        return -1  