class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        s_map = {}
        t_map = {}

        for x in range(len(s)):
            if s[x] in s_map:
                s_map[s[x]] += 1
            else:
                s_map[s[x]] = 1
        
        for y in range(len(t)):
            if t[y] in t_map:
                t_map[t[y]] += 1
            else:
                t_map[t[y]] = 1
            
        if s_map == t_map:
            return True
        else:
            return False

        