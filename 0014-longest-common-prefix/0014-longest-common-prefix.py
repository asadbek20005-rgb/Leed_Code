class Solution:
    def longestCommonPrefix(self, strs: list[str]) -> str:
        result = ""
        if len(strs) == 1:
            return strs[0]
        smallest_word = strs[0]
        for i in strs:
            if len(smallest_word) > len(i):
                smallest_word = i


        for i in range(len(smallest_word)):
            for j in strs:
                if smallest_word[i] != j[i]:
                    return result
            result+=smallest_word[i]
        
        return result