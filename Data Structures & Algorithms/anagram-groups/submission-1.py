from collections import defaultdict
class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        hashmap = defaultdict(list)
        for s in strs:
            freq_list = [0] * 26
            for i in s:
                index = ord(i) - ord('a')
                freq_list[index] += 1
            freq_tuple = tuple(freq_list)
            hashmap[freq_tuple].append(s)
        return list(hashmap.values())
