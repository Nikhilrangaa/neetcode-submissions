class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        s_map = {}
        t_map = {}

        for y in range(len(s)):
            if s[y] in s_map:
                s_map[s[y]] += 1
            else:
                s_map[s[y]] = 1
        
        for x in range(len(t)):
            if t[x] in t_map:
                t_map[t[x]] += 1
            else:
                t_map[t[x]] = 1
        
        if s_map == t_map:
            return True
        return False


        