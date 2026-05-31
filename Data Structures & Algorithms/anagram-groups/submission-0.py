class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        hashmap = {}
        for i in strs:
            if str(sorted(i)) in hashmap.keys():
                hashmap[str(sorted(i))].append(i)
            else:
                hashmap[str(sorted(i))] = [i]
        
        return list(hashmap.values())