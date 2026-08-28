class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        freq = {}
        for i in s:
            if i not in freq:
                freq[i] = 0
            freq[i] += 1
        for i in t:
            if i not in freq or freq[i] == 0:
                return False
            freq[i] -= 1
        return sum(freq.values()) == 0