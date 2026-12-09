class Solution:
    def longestCommonPrefix(self, strs: list[str]) -> str:
        result = ""
        smallest_word = strs[0]
        for i in strs:
            if len(smallest_word) > len(i):
                smallest_word = i
        for j in range(len(smallest_word)):
            for k in range(len(strs)):
                if smallest_word[j] != strs[k][j]:
                    return result
            result += smallest_word[j]

        return result
