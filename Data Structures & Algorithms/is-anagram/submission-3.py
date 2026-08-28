class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False
        from collections import defaultdict
        freq = defaultdict(int)
        for i in s:
            freq[i] += 1
        for i in t:
            if i in freq:
                freq[i] -= 1
            if i not in freq or freq[i] < 0:
                return False
        return True
