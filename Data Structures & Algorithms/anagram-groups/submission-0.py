class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        group = {}  
        for i in range(len(strs)):
            sorted_item = "".join(sorted(strs[i]))
            if sorted_item not in group:
                group[sorted_item] = []
            group[sorted_item].append(strs[i])
        return list(group.values())