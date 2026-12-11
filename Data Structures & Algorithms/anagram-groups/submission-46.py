class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        final_list = []
        groups = {}
        
        for s in range(len(strs)):
            count = [0] * 26
            for letter in strs[s]:
                count[ord(letter) - ord('a')] += 1
            
            key = tuple(count)

            if key not in groups:
                groups[key] = []
            
            groups[key].append(strs[s])
        
        return list(groups.values())






        