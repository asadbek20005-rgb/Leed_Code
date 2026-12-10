class Solution:
    def longestCommonPrefix(self, strs: list[str]) -> str:
        smallest_word = strs[0]
        result = ""
        for i in range(len(strs)):
            if len(smallest_word) > len(strs[i]):
                smallest_word = strs[i]
        
        for i in range(len(smallest_word)):
            for j in range(len(strs)):
                if smallest_word[i] != strs[j][i]:
                    return result
            
            result += smallest_word[i]
        return result