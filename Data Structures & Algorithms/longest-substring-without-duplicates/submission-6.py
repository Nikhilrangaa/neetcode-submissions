class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        l, r = 0, 0
        seen = set()
        count = 0

        while r < len(s):
            if s[r] not in seen:
                seen.add(s[r])
                r += 1
                count = max(count, len(seen))
            elif s[r] in seen:
                seen.remove(s[l])
                l += 1
        
        return count









        
        