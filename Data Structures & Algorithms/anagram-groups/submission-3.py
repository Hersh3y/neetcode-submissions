from collections import defaultdict
class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        hashmap = defaultdict(list)
        for s in strs:
            li = [0] * 26
            for c in s:
                index = ord(c) - ord('a')
                li[index] += 1
            tu = tuple(li)
            hashmap[tu].append(s)
        return list(hashmap.values())