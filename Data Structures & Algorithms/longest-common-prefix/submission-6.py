class Solution:
    def longestCommonPrefix(self, strs: List[str]) -> str:
        prefix = ""

        for i in range(len(strs[0])):
            for s in strs:
                if i >= len(s):
                    return prefix  
                elif strs[0][i] != s[i]:
                    return prefix
            prefix += s[i]
        
        return prefix


        