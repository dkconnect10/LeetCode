
class Solution:
    def largeGroupPositions(self, s: str) -> list[list[int]]:
        result = []
        i = 0

        while i < len(s):
            count = 1
            j = i + 1

            while j < len(s) and s[i] == s[j]:
                count += 1
                j += 1

            if count >= 3:
                result.append([i, j - 1])

            i = j

        return result
